"""Clock control: the same four sectors for eclipsing stars nearby. Repeating light curve (harmonics) + one time shift per sector; what is left after a straight line, minutes."""
import csv,glob,numpy as np
from astropy.io import fits
from multiprocessing import Pool
from clock import corr
S=[r for r in csv.DictReader(open('d/eb.csv'))][:24]; SEC=(12,39,65,103); H=14
def load(i):
    ra,de=float(S[i]['ra']),float(S[i]['dec']); o=[]
    for s in SEC:
        f=glob.glob(f'd/c_{i+1}_{s}/*.fits')
        if not f: return None
        d=fits.open(f[0])[1].data; t=np.array(d['TIME'],float); c=np.array(d['TIMECORR'],float); F=np.array(d['FLUX'],float); k=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2)); t,c,F=t[k],c[k],F[k]
        if len(t)<300 or np.median(F[:,3,3])<20: return None
        t=t-c+corr(t-c+2457000,ra,de); y=F[:,2:5,2:5].sum((1,2)); b=np.median(F[:,[0,0,6,6,0,3,6,3],[0,6,0,6,3,0,3,6]],1); y=y-9*b; w=1/48; u,j=np.unique(np.floor(t/w).astype(int),return_inverse=True); n=np.bincount(j); T=np.bincount(j,t)/n; Y=np.bincount(j,y)/n; b=np.bincount(j,b)/n; g=(n>=.5*np.median(n))&(np.abs(b-np.median(b))<8*1.4826*np.median(np.abs(b-np.median(b)))); T,Y=T[g],Y[g]; o.append((T,Y/np.median(Y)-1,b[g]))
    return o
def har(x): a=2*np.pi*np.outer(x,np.arange(1,H+1)); return np.c_[np.cos(a),np.sin(a)]
def solve(D,P,sh):
    X=[];Y=[]
    for q,(t,y,b) in enumerate(D):
        z=(t-t.mean())/14; B=np.c_[np.ones(len(t)),z,z*z,z**3,(b-b.mean())/(b.std()+1e-9)]; M=np.zeros((len(t),20)); M[:,5*q:5*q+5]=B; X.append(np.c_[har(((t-3077-sh[q])/P)%1),M]); Y.append(y)
    X=np.concatenate(X);Y=np.concatenate(Y); w=np.ones(len(Y))
    for _ in range(3): c=np.linalg.lstsq(X*w[:,None],Y*w,rcond=None)[0]; r=Y-X@c; s=1.4826*np.median(np.abs(r)); w=1/np.sqrt(1+(r/3/s)**2)
    return X,Y,c,r,s,w
def one(i):
    D=load(i)
    if D is None: return i,None
    P0=1/float(S[i]['frequency']); best=(9e9,)
    mid=D[2:3]
    # period: first inside sectors, then finer
    for wid,n in ((3e-4,161),(4e-5,81),(1e-5,41)):
        g=P0*(1+np.linspace(-wid,wid,n)); v=[]
        tt=np.concatenate([d[0] for d in D]); yy=np.concatenate([d[1]-np.median(d[1]) for d in D])
        for P in g: X=np.c_[har((tt-3077)/P%1),np.ones(len(tt))]; A=X.T@X; bb=X.T@yy; v.append(-bb@np.linalg.solve(A+1e-9*np.eye(len(A)),bb))
        P0=g[int(np.argmin(v))]
    sh=np.zeros(4); E=np.ones(4)
    for _ in range(6):
        X,Y,c,r,s,w=solve(D,P0,sh); q0=0
        for q,(t,y,b) in enumerate(D):
            a=2*np.pi*np.outer(((t-3077-sh[q])/P0)%1,np.arange(1,H+1)); m=np.arange(1,H+1); dy=-(-np.sin(a)*m@c[:H]+np.cos(a)*m@c[H:2*H])*2*np.pi/P0; k=slice(q0,q0+len(t)); q0+=len(t); B=np.c_[dy,X[k][:,2*H+5*q:2*H+5*q+5]]; W=w[k][:,None]; z=np.linalg.lstsq(B*W,r[k]*w[k],rcond=None)[0]; V=np.linalg.inv((B*W).T@(B*W)); sh[q]+=np.clip(z[0],-.02,.02); E[q]=np.sqrt(V[0,0])*s
    N=np.array([round((d[0].mean()-3077)/P0) for d in D],float); sh1=sh*1440; L=np.c_[np.ones(4),N]; W=1/np.hypot(E*1440,.1); b=np.linalg.lstsq(L*W[:,None],sh1*W,rcond=None)[0]; return i,(P0,sh1-L@b,E*1440,s,-np.min(v)/np.sum(yy**2),N)
if __name__=='__main__':
    with Pool(9) as p: O=p.map(one,range(len(S)),chunksize=1)
    U=np.array([3.13,-1.70,-2.48,2.19]); keep=[]
    for i,o in O:
        if o is None: print(i+1,'not usable'); continue
        P,r,E,s,x,N=o; bad='' if E.max()<1.5 and x>.6 else ' (weak)'; 
        if not bad: keep.append((r,E))
        print('%2d G %.1f P %.6f explained %.2f left over S12 %.2f S39 %.2f S65 %.2f S103 %.2f, errors %s%s; like our star: %.2f'%(i+1,float(S[i]['phot_g_mean_mag']),P,x,*r,np.round(E,2),bad,r@U/(U@U)))
    R=np.array([a for a,_ in keep]); print('good stars',len(R),'median per sector',np.round(np.median(R,0),2),'half-spread',np.round(1.4826*np.median(np.abs(R-np.median(R,0)),0),2)); print('our star            ',U)
