"""TESS light of TIC 56155818 from raw cutouts: 30-minute points, 3x3 pixels, common trends from far pixels, slow trends from 1.2-day knots with the eclipse windows left out. Electrons per second."""
import glob,re,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import warnings; warnings.filterwarnings('ignore')
RA,DE=126.726775,-31.916713; P=9.79979; EP=1521.6358; OFF=5.005
mad=lambda v:1.4826*np.median(np.abs(v-np.median(v)))
def load(f):
    h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0); w=WCS(h[2].header); x,y=w.all_world2pix(RA,DE,0); return t[ok],F[ok],float(x),float(y)
def phase(t,c=EP): return (t-c+P/2)%P-P/2
def window(t,h=.17): return (np.abs(phase(t))<h)|(np.abs(phase(t,EP+OFF))<h)
def one(f,mask=window,cx=None,ret=False,bin=48):
    s=int(re.search(r'tc_t_(\d+)',f)[1]); t,F,x0,y0=load(f); u,i=np.unique(np.floor(t*bin).astype(int),return_inverse=True); n=np.bincount(i); ny,nx=F.shape[1:]
    C=np.array([np.bincount(i,F[:,r,c]) for r in range(ny) for c in range(nx)]).T/n[:,None]; T=np.bincount(i,t)/n; k=n>=.5*np.median(n); T,C=T[k],C[k]; yy,xx=np.mgrid[:ny,:nx]; X0,Y0=(x0,y0) if cx is None else cx
    ap=(np.abs(xx-round(X0))<=1)&(np.abs(yy-round(Y0))<=1); m=np.median(C,0); far=(np.hypot(xx-x0,yy-y0)>3.2).ravel(); bg=np.median(C[:,far&(m<np.percentile(m[far],40))],1); g=np.abs(bg-np.median(bg)); k=g<5*1.4826*np.median(g)+4; T,C=T[k],C[k]
    out=C[:,far]; out=out[:,out.std(0)>0]; out=out-out.mean(0); U=np.linalg.svd(out/out.std(0),full_matrices=False)[0][:,:5]; kn=np.arange(T[0],T[-1]+1.2,1.2); H=np.clip(1-np.abs(T[:,None]-kn[None])/1.2,0,None); M=np.c_[H,U]; ok=~mask(T); H2=H[ok].sum(0)>2; M=M[:,np.r_[H2,np.ones(5,bool)]]
    def clean(Y):
        w=ok.astype(float)
        for _ in range(8): c=np.linalg.lstsq(M*w[:,None],Y*w,rcond=1e-8)[0]; r=Y-M@c; sd=mad(r[ok]); w=ok/np.sqrt(1+(r/2.5/sd)**2)
        return r,sd
    if ret: return s,T,np.array([clean(C[:,j])[0] for j in range(C.shape[1])]).T.reshape(-1,ny,nx),x0,y0
    r,sd=clean(C[:,ap.ravel()].sum(1)); return s,T,r,np.full(len(T),sd)
files=sorted(glob.glob('d/tc_t_*/*.fits'))
if __name__=='__main__':
    Z=[one(f) for f in files]; np.savez('d/lc.npz',s=np.concatenate([np.full(len(z[1]),z[0]) for z in Z]),t=np.concatenate([z[1] for z in Z]),y=np.concatenate([z[2] for z in Z]),e=np.concatenate([z[3] for z in Z]))
    for z in Z: print('S%d points %d noise %.2f e/s'%(z[0],len(z[1]),z[3][0]),' '.join('%s %.1f'%(n,-np.median(z[2][np.abs(phase(z[1],c))<.06])) if (np.abs(phase(z[1],c))<.06).sum()>2 else n+' -' for n,c in (('A',EP),('B',EP+OFF))))
    t=np.concatenate([z[1] for z in Z]); y=np.concatenate([z[2] for z in Z])
    for n,c in (('A',EP),('B',EP+OFF)): p=phase(t,c)*24; print(n,' '.join('%.1f:%.1f'%(h,np.median(y[np.abs(p-h)<.25])) for h in np.arange(-5,5.1,.5)))
    b=np.floor(((t-EP)%P)/P*100).astype(int); print('whole cycle, 100 steps',' '.join('%.1f'%np.median(y[b==i]) for i in range(100)))
