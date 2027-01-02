"""The dips of TIC 63940954 in TESS sectors 4, 30, 97, 107 and 108: times, shape, second dip."""
import glob,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from sunclock import corr
warnings.filterwarnings('ignore')
RA,DE,P,T0=36.06607,-19.96845,15.478645,2122.61436
def lc(s,r=2.1):
    h=fits.open(glob.glob(f'd/t/tic/{s}/*.fits')[0]);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float);g=np.isfinite(t)&((np.array(d['QUALITY'])&~0x1000)==0)&np.isfinite(F).all((1,2))&(F.sum((1,2))>0);t,c,F=t[g],c[g],F[g];tc=t-c+corr(t-c+2457000,RA,DE);I=np.median(F,0);x,y=WCS(h[2].header).all_world2pix(RA,DE,0);b=np.median(F[:,I<np.percentile(I,20)],1);yy,xx=np.mgrid[:11,:11];m=np.hypot(xx-x,yy-y)<r;f=F[:,m].sum(1)-b*m.sum();return tc,f/np.median(f),b
if __name__=='__main__':
    for s in(4,30,97,107,108):
        t,f,b=lc(s);np.save(f'd/lc{s}.npy',np.c_[t,f]);k=np.round((t-T0)/P)
        for nm,off in(('main',0),('second?',None)):
            if off is None:continue
            for j in sorted(set(k)):
                x=t-T0-j*P;q=abs(x)<.6
                if (abs(x)<.14).sum()<4:continue
                o=q&(abs(x)>.2);p=np.polyfit(x[o],f[o],1) if o.sum()>8 else [0,1];r=f/np.polyval(p,x);print('S%d turn %d:'%(s,j),' '.join('%+.2f:%.4f'%(a,r[abs(x-a)<.02].mean()) for a in np.arange(-.24,.25,.04) if (abs(x-a)<.02).any()),'| in',(abs(x)<.14).sum(),'out',o.sum(),'noise %.5f'%(1.48*np.median(abs(np.diff(f[q])))/1.414))
