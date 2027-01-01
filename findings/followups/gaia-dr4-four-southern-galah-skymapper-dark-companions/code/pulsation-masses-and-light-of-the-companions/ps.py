"""Power spectrum of a giant from all TESS sectors: SAP flux, own high-pass (1.5 d), one spectrum per sector (weighted mean) and a joint one."""
import glob,numpy as np,sys
from astropy.io import fits
from astropy.timeseries import LombScargle
from scipy.ndimage import median_filter
def sector(f,win=1.0):
    h=fits.open(f);d=h[1].data;t=d['TIME'].astype(float);y=d['SAP_FLUX'].astype(float);q=d['QUALITY'];g=np.isfinite(t)&np.isfinite(y)&(q==0);t,y,o=t[g],y[g],d['ORBITID'][g]
    T,Y=[],[]
    if len(t)<300:return None
    br=np.r_[0,np.where(np.diff(t)>.3)[0]+1,len(t)];dt=np.median(np.diff(t))
    for a,b in zip(br[:-1],br[1:]):
        if (b-a)*dt<2:continue
        tt,yy=t[a:b],y[a:b]/np.median(y[a:b]);n=max(3,int(win/dt))
        pad=np.r_[2*yy[0]-yy[1:n+1][::-1],yy,2*yy[-1]-yy[-n-1:-1][::-1]] if b-a>n+1 else None
        if pad is None:continue
        k=np.hanning(n+2)[1:-1];k/=k.sum();tr=np.convolve(median_filter(pad,5),k,'same')[n:-n] if 0 else np.convolve(pad,k,'same')[n:n+len(yy)]
        r=yy-tr;s=1.4826*np.median(abs(r-np.median(r)));m=abs(r)<4*s;m&=(tt>tt[0]+.15)&(tt<tt[-1]-.05)
        T.append(tt[m]);Y.append(r[m])
    if not T:return None
    return np.concatenate(T),np.concatenate(Y)*1e6,dt
def load(tic):
    L=[]
    for f in sorted(glob.glob(f'd/lc/*{int(tic):016d}*')):
        s=sector(f)
        if s:L.append((int(f.split('_s')[1][:4]),)+s)
    return L
F=np.arange(8,270,.04)                         # microhertz
def joint(L,f=F):
    t=np.concatenate([l[1] for l in L]);y=np.concatenate([l[2] for l in L]);w=np.concatenate([np.full(len(l[1]),np.sqrt(np.mean(np.diff(l[2])**2)/2)*np.sqrt(1)) for l in L])
    ok=np.ones(len(t),bool);ls=LombScargle(t,y,w,fit_mean=False,center_data=False)
    p=ls.power(f*.0864,normalization='psd',method='fast',assume_regular_frequency=True) if 0 else ls.power(f*.0864,normalization='psd')
    return p*4/np.sum(1/w**2)                   # amplitude^2, ppm^2
def persec(L,df=.4,fmax=270):
    f=np.arange(8,fmax,df);P=0;W=0
    for s,t,y,dt in L:
        v=np.mean(np.diff(y)**2)/2;span=len(t)*dt*.0864
        p=LombScargle(t,y,fit_mean=False,center_data=False).power(f*.0864,normalization='psd')*4/len(t)*span  # ppm^2/uHz
        w=1/(v*dt)
        w=w*len(t)*dt
        if f.max()*.0864>.5/dt:p[f*.0864>.5/dt]=0
        P=P+p*w;W=W+w*(f*.0864<.5/dt)
    return f,P/W
if __name__=='__main__':
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    N=sys.argv[1:];fg,ax=plt.subplots(len(N),1,figsize=(11,3*len(N)),squeeze=False)
    from multiprocessing import Pool
    for a,n in zip(ax[:,0],N):
        L=load(n);f,p=persec(L);k=np.ones(12)/12;a.loglog(f,p,lw=.4,c='.6');a.loglog(f,np.convolve(p,k,'same'),c='r');a.set_title(f'{n} {len(L)} sectors noise {[int(np.sqrt(np.mean(np.diff(l[2])**2)/2)) for l in L][:30:4]}',fontsize=8);a.grid(which='both',alpha=.3)
    plt.tight_layout();plt.savefig('ps_'+N[0]+'.png',dpi=70)
