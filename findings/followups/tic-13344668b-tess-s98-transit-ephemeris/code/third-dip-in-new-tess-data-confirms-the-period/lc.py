"""TIC 13344668: own TESS light from 15x15-pixel cutouts; the star's own sun correction; sky from the darkest pixels near the star; also a local sky plane"""
import glob,re,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from clock import corr
RA,DE=78.719797,-29.729624; AP={'small':1.2,'mid':1.6,'large':2.3}
def load(f):
    h=fits.open(f); d=h[1].data; s=int(re.search(r'tc_w_(\d+)',f)[1]); t=np.array(d['TIME'],float); c=np.array(d['TIMECORR'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); k=np.isfinite(t)&np.isfinite(F).all((1,2)); t,c,F,q=t[k],c[k],F[k],q[k]; raw=t.copy(); t=t-c+corr(t-c+2457000,RA,DE); x0,y0=[float(v) for v in WCS(h[2].header).all_world2pix(RA,DE,0)]
    return dict(s=s,t=t,F=F,q=q,x0=x0,y0=y0,shift=(t-raw)*1440)
def light(D):
    F=D['F']; yy,xx=np.mgrid[:15,:15]; r=np.hypot(xx-D['x0'],yy-D['y0']); g=D['q']==0; lo=np.argsort(np.nanmedian(F[g],0)*1.); M=np.median(F[g],0); ref=M-np.median(M[(r>3)&(r<7)]); sky=(r>3)&(r<6.5)&(ref<np.percentile(ref[(r>3)&(r<6.5)],50))
    X=np.c_[np.ones(sky.sum()),(xx-D['x0'])[sky],(yy-D['y0'])[sky]]; low=np.percentile(F[:,sky].mean(1),20); base=np.median(F[(F[:,sky].mean(1)<=low)&g],0); dF=F-base; co=np.linalg.lstsq(X,dF[:,sky].T,rcond=None)[0]
    o={}
    for n,a in AP.items(): w=r<=a; pl=(np.c_[np.ones(w.sum()),(xx-D['x0'])[w],(yy-D['y0'])[w]]@co).sum(0); b0=np.median(base[sky])*w.sum(); o[n]=F[:,w].sum(1)-pl-b0
    return o,F[:,sky].mean(1)
if __name__=='__main__':
    S5,S98=2458445.04560-2457000,2460991.26843-2457000; P=(S98-S5)/18
    for f in sorted(glob.glob('d/tc_w_*/*.fits'),key=lambda x:int(re.search(r'tc_w_(\d+)',x)[1])):
        D=load(f); o,sky=light(D); t=D['t']; k=D['q']==0; k5=np.round((t-S5)/P); print('S%d  BJD-2457000 %.2f to %.2f, %d points (%d clean), step %.0f s, light %.0f, sky %.0f to %.0f, our clock minus archive %.2f min'%(D['s'],t[0],t[-1],len(t),k.sum(),np.median(np.diff(t))*86400,np.median(o['mid'][k]),*np.percentile(sky,[2,98]),np.median(D['shift'])),'| dips of the 141.457-d period inside:',[(int(n),round(S5+n*P,3)) for n in np.unique(k5) if t[0]<S5+n*P<t[-1]]); np.savez('d/lc_%d.npz'%D['s'],t=t,q=D['q'],sky=sky,**o)
