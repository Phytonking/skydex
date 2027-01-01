"""Own TESS light of TIC 446171342 from 15x15-pixel cutouts; the star's own sun correction; sky from the darkest pixels near the star; also a local sky plane"""
import glob,re,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from clock import corr
from cfg import S as CF,N
RA,DE=CF['ra'],CF['de']; AP={'small':1.6,'mid':2.3,'large':3.2}
def load(f):
    h=fits.open(f); d=h[1].data; s=int(re.search(r'tc_._(\d+)',f)[1]); t=np.array(d['TIME'],float); c=np.array(d['TIMECORR'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); k=np.isfinite(t)&np.isfinite(F).all((1,2)); t,c,F,q=t[k],c[k],F[k],q[k]; raw=t.copy(); t=t-c+corr(t-c+2457000,RA,DE); x0,y0=[float(v) for v in WCS(h[2].header).all_world2pix(RA,DE,0)]
    return dict(s=s,t=t,F=F,q=q,x0=x0,y0=y0,shift=(t-raw)*1440)
def light(D):
    F=D['F']; yy,xx=np.mgrid[:15,:15]; r=np.hypot(xx-D['x0'],yy-D['y0']); g=D['q']==0; lo=np.argsort(np.nanmedian(F[g],0)*1.); M=np.median(F[g],0); ref=M-np.median(M[(r>4.2)&(r<7)]); sky=(r>4.2)&(r<7)&(ref<np.percentile(ref[(r>4.2)&(r<7)],50))
    X=np.c_[np.ones(sky.sum()),(xx-D['x0'])[sky],(yy-D['y0'])[sky]]; low=np.percentile(F[:,sky].mean(1),20); base=np.median(F[(F[:,sky].mean(1)<=low)&g],0); dF=F-base; co=np.linalg.lstsq(X,dF[:,sky].T,rcond=None)[0]
    o={}
    for n,a in AP.items(): w=r<=a; pl=(np.c_[np.ones(w.sum()),(xx-D['x0'])[w],(yy-D['y0'])[w]]@co).sum(0); b0=np.median(base[sky])*w.sum(); o[n]=F[:,w].sum(1)-pl-b0
    return o,F[:,sky].mean(1)
if __name__=='__main__':
    for f in sorted([x for x in glob.glob('d/tc_'+N+'_*/*.fits') ],key=lambda x:int(re.search(r'tc_._(\d+)',x)[1])):
        D=load(f); o,sky=light(D); t=D['t']; k=D['q']==0; T0,P=CF['T0'],CF['P']; n=np.arange(-10,300); c=T0+n*P
        print('S%d  BJD-2457000 %.2f to %.2f, %d points (%d clean), step %.0f s, light %.0f, sky %.0f to %.0f, our clock minus archive %.2f min'%(D['s'],t[0],t[-1],len(t),k.sum(),np.median(np.diff(t))*86400,np.median(o['mid'][k]),*np.percentile(sky,[2,98]),np.median(D['shift'])),'| dips foretold by the entry inside:',[round(float(x),2) for x in c if t[0]<x<t[-1]]); np.savez('d/lc_%s_%d.npz'%(N,D['s']),t=t,q=D['q'],sky=sky,**o)
