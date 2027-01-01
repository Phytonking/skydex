"""Is the 0.5 arcsec offset real? Where does the same recipe put the star itself, and where does it put its lost light, when the star images are made wider or narrower, the background or noise treatment changes, or pixels near the giant are left out?"""
import glob,sys,numpy as np
import pix;from pix import *
from scipy.ndimage import gaussian_filter
fg=np.arange(-2,2.01,.1)
def q1(a):
    f,blur,mode,own=a;h=fits.open(f);hd=h[0].header;d=h[1].data;q=hd['QUARTER'];t=np.array(d['TIME'],float);Y=np.array(d['FLUX'],float);ok=np.isfinite(t)&((np.array(d['QUALITY'])&BAD)==0);t,Y=t[ok],Y[ok];ap=h[2].data;use=(ap&1)>0;use&=np.isfinite(Y).mean(0)>.95;Y=Y[:,use];k=np.isfinite(Y).all(1);t,Y=t[k],Y[k];yy,xx=[z[use]*1. for z in np.mgrid[:ap.shape[0],:ap.shape[1]]];w=WCS(h[2].header);s=w.wcs_world2pix(np.c_[ra,de],0);I,cd=prf(hd['MODULE'],hd['OUTPUT'],h[2].header['CRVAL1P']+2,h[2].header['CRVAL2P']+2)
    if blur:I=gaussian_filter(I,blur/cd)
    im=np.median(Y,0);fl=10**(-.4*(mag-mag[0]));g=int(np.argmin(np.where(sep>5,mag,99)));rest=[j for j in range(len(s)) if j not in(0,g)]
    E=1/3600/np.cos(np.radians(DE));J=w.wcs_world2pix(np.array([[RA+E,DE],[RA,DE+1/3600]]),0)-w.wcs_world2pix(np.array([[RA,DE]]),0);W=1/np.sqrt(im.clip(50)+(.03*im.max())**2)
    star=lambda j,p:img(I,cd,xx-s[j,0]-p[0],yy-s[j,1]-p[1])
    def A(p):T=star(0,(p[0]+p[2],p[1]+p[3]));return np.c_[T+sum(star(j,p)*fl[j] for j in rest),star(g,p),np.ones(len(xx))]
    def rs(p):a_=A(p);return (a_@np.linalg.lstsq(a_*W[:,None],im*W,rcond=None)[0]-im)*W
    p=min((least_squares(rs,[x,y,0,0],diff_step=.02,x_scale=.1) for x in(-.1,.1) for y in(-.1,.1)),key=lambda r:r.cost).x;ew=np.linalg.solve(J.T,p[2:])    # star's own apparent place, arcsec east, north
    pp=p if own else np.r_[p[:2]+0,0,0]
    if not own:
        r2=least_squares(lambda z:rs(np.r_[z,0,0]),[0,0],diff_step=.02);pp=np.r_[r2.x,0,0]
    L=[v for v in (loss(t,Y,x) for x in T0+P*np.arange(-60,60)) if v is not None]
    if not L:return None
    r=np.random.default_rng(q);N=[]
    while len(N)<300:
        x=r.uniform(t[0]+1,t[-1]-1);ph=(x-T0+P/2)%P-P/2
        if abs(ph)>1.2:
            v=loss(t,Y,x)
            if v is not None:N.append(v)
    N=np.array(N);n=len(L);C=np.cov(N.T);C=(np.diag(np.diag(C)) if mode=='diag' else .85*C+.15*np.diag(np.diag(C)))+np.eye(len(C))*1e-4*np.trace(C)/len(C)
    if mode=='far':C[np.diag_indices(len(C))]+=np.where(star(g,pp)>.35*star(0,pp)+.01,1e9,0)
    Ci=np.linalg.inv(C)*n;H=np.array([[img(I,cd,xx-s[0,0]-pp[0]-pp[2]-e*J[0,0]-m*J[1,0],yy-s[0,1]-pp[1]-pp[3]-e*J[0,1]-m*J[1,1]) for m in fg] for e in fg]);return H@(Ci@np.mean(L,0)),np.einsum('abi,ij,abj->ab',H,Ci,H),ew,n,q,im,H[20,20]
if __name__=='__main__':
    fs=sorted(glob.glob('d/*targ.fits.gz'))
    V=[('as before',0,'cov',0),('star images 0.15 pixel wider',.15,'cov',0),('0.3 pixel wider',.3,'cov',0),('simple noise, pixels independent',0,'diag',0),('pixels of the giant left out',0,'far',0),('measured from where the star itself appears',0,'cov',1),('same, 0.15 pixel wider',.15,'cov',1),('same, pixels independent',0,'diag',1)]
    with Pool(9) as p:
        for nm,*o in V:
            R=[r for r in p.map(q1,[(f,*o) for f in fs],chunksize=1) if r];fn=sum(r[0] for r in R);fd=sum(r[1] for r in R);f=fn**2/fd*(fn>0);i=np.unravel_index(f.argmax(),f.shape);e=np.array([r[2] for r in R]);print('%-44s lost light east %+.1f north %+.1f (better than on the star by %.1f) | star itself appears east %+.2f north %+.2f, scatter of quarters %.2f %.2f'%(nm,fg[i[0]],fg[i[1]],f.max()-f[20,20],*np.median(e,0),*e.std(0)),flush=True)
