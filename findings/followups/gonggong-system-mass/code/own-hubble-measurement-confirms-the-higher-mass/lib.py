"""Shared tools: cut out the target, spline star image (half-pixel knots), frame centring, moon fit."""
import glob,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter,median_filter
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix,diags,identity,kron
from scipy.sparse.linalg import spsolve
warnings.filterwarnings('ignore')
R=18; H=0.5; K=int((R+3)/H); N=2*K+1          # cut-out half width (pix), knot spacing (pix), knots
BAD=~(64|2048|4096|8192)&0x7fff                # bits kept: 64 warm, 2048 A-to-D, 4096/8192 old cosmic-ray flags
def find(a,b,ok,lo=(215,215),hi=(345,345)):
    """Brightest source that is as wide as a star (rejects cosmic rays): peak / 11x11 light between 0.05 and 0.25 and round"""
    x=np.where(ok,a-b,0); m=median_filter(x,3); s=gaussian_filter(m,1.2); s[:lo[1]]=0;s[hi[1]:]=0;s[:,:lo[0]]=0;s[:,hi[0]:]=0
    return np.unravel_index(s.argmax(),s.shape)
def load(f,near=None):
    h=fits.open(f); a=h[1].data.astype(float); q=h[3].data; ok=(q&BAD)==0; b=np.median(a[ok]); w=WCS(h[1].header,h)
    if near is None: j,i=find(a,b,ok)
    else: i,j=near
    Y,X=np.mgrid[j-R:j+R+1,i-R:i+R+1]
    d=a[Y,X]; e=1e-3
    # local sky axes: d(east,north)/d(x,y) in mas per pixel, distortion included
    def sky(x,y): return np.array(w.all_pix2world(x,y,0))
    r0=sky(i,j); J=np.zeros((2,2))
    for k,(dx,dy) in enumerate(((5,0),(0,5))):
        p=sky(i+dx,j+dy);m=sky(i-dx,j-dy); J[:,k]=[(p[0]-m[0])*np.cos(np.radians(r0[1]))*3.6e6/10,(p[1]-m[1])*3.6e6/10]
    return dict(name=f.split('/')[-1][:9],visit=f.split('/')[-1][:6],filt=h[0].header['FILTER'],mjd=h[0].header['EXPSTART']+h[0].header['EXPTIME']/2/86400,exp=h[0].header['EXPTIME'],
        d=d,X=X.astype(float),Y=Y.astype(float),ok=ok[Y,X]&np.isfinite(d),c=np.array([i,j],float),b=b,F=max((d-b)[R-5:R+6,R-5:R+6].sum(),100),J=J,near=(i,j))
def ev(C,dx,dy): return map_coordinates(C,[dy/H+K,dx/H+K],order=3,prefilter=False,mode='constant')
def star(C,f,c=None):
    c=f['c'] if c is None else c
    return ev(C,f['X']-c[0],f['Y']-c[1])
def var(f,m): return np.maximum(f['b'],1)+np.maximum(m,0)+3.1**2+(0.01*m)**2
def b3(t): # cubic B-spline weights for the 4 knots around t (fraction)
    return np.stack([(1-t)**3,3*t**3-6*t**2+4,-3*t**3+3*t**2+3*t+1,t**3])/6
D=diags([1,-2,1],[0,1,2],shape=(N-2,N)); I=identity(N); DY=kron(D,I).tocsr();DX=kron(I,D).tocsr()
def wt(M,d): return M.T@diags(1/(abs(M)@(1/d)))@M   # smoothing that follows the local weight of the data
def build(fr,sub=None,reg=3e-2):
    """Least-squares star image from frames (each: centre, light, background known); sub = list of light to take off first (the moon)"""
    A=None;B=np.zeros(N*N)
    for n,f in enumerate(fr):
        g=f['ok']&f['good']; u=((f['X']-f['c'][0])/H+K)[g];v=((f['Y']-f['c'][1])/H+K)[g]
        q=(np.abs(u-K)<K-3)&(np.abs(v-K)<K-3); g=g.copy(); g[g]=q; u=u[q];v=v[q]
        iu=np.floor(u).astype(int);iv=np.floor(v).astype(int);wu=b3(u-iu);wv=b3(v-iv)
        y=(f['d']-f['b']-(0 if sub is None else sub[n]))[g]/f['F']; W=f['F']**2/var(f,f['m'])[g]
        r=np.arange(len(y));rows=[];cols=[];vals=[]
        for a in range(4):
            for b in range(4): rows.append(r);cols.append((iv-1+a)*N+iu-1+b);vals.append(wv[a]*wu[b])
        M=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(len(y),N*N)).tocsr()
        P=M.T@diags(W)@M; A=P if A is None else A+P; B+=M.T@(W*y)
    s=np.median(A.diagonal()[A.diagonal()>0])
    d=np.maximum(A.diagonal(),1e-4*s)
    C=spsolve((A+reg*(wt(DX,d)+wt(DY,d))+1e-6*diags(d)).tocsc(),B).reshape(N,N)
    return C
def centre(C,f,sub=0,clip=5,tol=0.02):
    """Centre, light and background of one frame; marks cosmic rays"""
    f['good']=f.get('good',np.ones_like(f['ok']))
    for it in range(3):
        g=f['ok']&f['good']; sg=np.sqrt(var(f,f.get('m',0*f['d'])))
        def res(p): return (((f['d']-sub-p[3]-p[2]*ev(C,f['X']-p[0],f['Y']-p[1]))/sg)[g])
        r=least_squares(res,[*f['c'],f['F'],f['b']],x_scale=[.01,.01,f['F']*.01,.1],loss='linear')
        f['c']=r.x[:2];f['F']=r.x[2];f['b']=r.x[3];f['m']=f['F']*star(C,f)
        z=(f['d']-sub-f['b']-f['m'])/np.sqrt(var(f,f['m'])); f['good']=np.abs(z)*np.sqrt(var(f,f['m']))<clip*np.sqrt(var(f,f['m']))+tol*f['m']   # tol: never throw out the core for a small misfit
    f['chi']=float(np.sqrt(np.mean(z[f['ok']&f['good']]**2)))
    return f
def first(f):
    """rough centre by centroid"""
    for _ in range(6):
        r=np.hypot(f['X']-f['c'][0],f['Y']-f['c'][1])<3.5; g=r&f['ok']; w=np.maximum(f['d']-f['b'],0)*g
        f['c']=np.array([(w*f['X']).sum(),(w*f['Y']).sum()])/w.sum()
    return f
