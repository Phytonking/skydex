"""Depth of a 3.1-hour dip at given times: +-0.5 d around the time, a cubic curve for the star's own waves, image shift and sky, and a trapezoid. Errors come from the same measurement at all other times of the sector.
Fixed before the dips of sector 78 were read. Sources: own (raw images), qlp (SAP), spoc (PDCSAP)."""
import sys,glob,os,numpy as np
from astropy.io import fits
P,T0=9.25598,2835.641; DUR=3.1/24; ING=.25/24; mad=lambda v:1.4826*np.median(np.abs(v-np.median(v)))
def load(src,s):
    if src=='own':
        f=f'd/own_{s}.npz'
        if not os.path.exists(f): return None
        z=np.load(f); return z['t'],z['y'],np.c_[z['cx'],z['cy'],z['sky']/1e3]
    f=[g for g in glob.glob(f'd/q0?_{s:04d}.fits' if src=='qlp' else f'd/s_{s:04d}.fits')]
    if not f: return None
    d=fits.open(f[0])[1].data; t=np.array(d['TIME'],float); y=np.array(d['SAP_FLUX' if src=='qlp' else 'PDCSAP_FLUX'],float); q=np.array(d['QUALITY']); q=(q&~(1<<30))if src=='qlp' else q; k=np.isfinite(t)&np.isfinite(y)&(q==0); t,y=t[k],y[k]; X=(np.c_[d['SAP_X'],d['SAP_Y'],np.array(d['SAP_BKG'])/1e3] if src=='qlp' else np.c_[d['POS_CORR1'],d['POS_CORR2']]).astype(float)[k]
    u,i=np.unique(np.floor(t*144).astype(int),return_inverse=True); n=np.bincount(i); return np.bincount(i,t)/n,np.bincount(i,y)/n/np.median(y),np.array([np.bincount(i,X[:,j])/n for j in range(X.shape[1])]).T
def trap(x): return np.clip((DUR/2-np.abs(x))/ING,0,1)
def depth(t,y,X,c,h=.5):
    k=np.abs(t-c)<h; x=t[k]-c; tr=trap(x); dt=np.median(np.diff(t))
    if tr.sum()<.6*(DUR-ING)/dt or (x<-DUR/2).sum()<2*DUR/dt*.6 or (x>DUR/2).sum()<2*DUR/dt*.6: return np.nan
    Z=X[k]-X[k].mean(0); Z=Z[:,Z.std(0)>1e-9]; M=np.c_[np.ones(len(x)),x,x**2,x**3,Z,-tr]; w=np.ones(len(x)); yy=y[k]
    for _ in range(8): b=np.linalg.lstsq(M*w[:,None],yy*w,rcond=1e-10)[0]; r=yy-M@b; w=1/np.sqrt(1+(r/2.5/mad(r))**2)
    return b[-1]*1e6
def sector(src,s,plant=0):
    z=load(src,s)
    if z is None: return None
    t,y,X=z; n=np.arange(np.ceil((t[0]-T0)/P),np.floor((t[-1]-T0)/P)+1); C=T0+n*P; G=np.arange(t[0]+.2,t[-1]-.2,1/24); G=G[np.min(np.abs(G[:,None]-C[None]),1)>.25] if len(C) else G
    if plant: y=y.copy(); y=y-plant*1e-6*sum(trap(t-c-2.2) for c in C)
    D=np.array([depth(t,y,X,g) for g in G]); return C,D[np.isfinite(D)],(lambda sh=0:np.array([depth(t,y,X,c+sh) for c in C])),n
S=(18,19,25,52,58,59,73,78,79,85,86)
if __name__=='__main__':
    print('noise of one dip, ppm (scatter at other times), and what 712 ppm dips planted 2.2 days later give')
    for src in ('own','qlp','spoc'):
        for s in S:
            r=sector(src,s,712)
            if r is None: print(src,s,'-'); continue
            r0=sector(src,s); print(src,s,'noise %.0f (n %d), median %.0f; planted: %s'%(mad(r0[1]),len(r0[1]),np.median(r0[1]),np.round(r[2](2.2)-r0[2](2.2))))
