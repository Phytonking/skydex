"""TIC 250367029: own TESS light from 15x15-pixel cutouts; the star's own sun correction; sky from the darkest pixels near the star; also a local sky plane"""
import glob,re,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from clock import corr
RA,DE=223.731888,-50.391378; AP={'small':1.2,'mid':1.6,'large':2.3}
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
    for f in sorted([x for x in glob.glob('d/tc_w_*/*.fits') if '_900' not in x],key=lambda x:int(re.search(r'tc_w_(\d+)',x)[1])):
        D=load(f); o,sky=light(D); t=D['t']; k=D['q']==0; T0,P=4154.486,27.26823; n=np.arange(-120,20); c=T0+n*P; c0=T0+np.arange(-150,20)*22.3095
        print('S%d  BJD-2457000 %.2f to %.2f, %d points (%d clean), step %.0f s, light %.0f, sky %.0f to %.0f, our clock minus archive %.2f min'%(D['s'],t[0],t[-1],len(t),k.sum(),np.median(np.diff(t))*86400,np.median(o['mid'][k]),*np.percentile(sky,[2,98]),np.median(D['shift'])),'| dips of the 27.268-d period inside:',[round(float(x),2) for x in c if t[0]<x<t[-1]]); np.savez('d/lc_%d.npz'%D['s'],t=t,q=D['q'],sky=sky,**o)
    # rule for all sectors: no light from the other side of a gap longer than 2.4 hours that lies within 0.8 days of a dip
    for s,c in ((11,1618.53),(38,2354.77),(65,3091.01),(102,4127.21),(103,4154.48)):
        f=f'd/lc_{s}.npz'; z=dict(np.load(f)); t,g=z['t'],z['q']==0; u=t[g]; j=np.where(np.diff(u)>.1)[0]; z['use']=np.ones(len(t),bool)
        for a,b in zip(u[j],u[j+1]):
            if c-.8<b<c: z['use']&=~((t<=a+.001)&(t>c-1.2)); print('S%d: gap %.2f to %.2f before the dip, earlier light not used'%(s,a,b))
            if c<a<c+.8: z['use']&=~((t>=b-.001)&(t<c+1.2)); print('S%d: gap %.2f to %.2f after the dip, later light not used'%(s,a,b))
        np.savez(f,**z)
