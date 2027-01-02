"""Own TESS brightness (electrons per second) of the group around TIC 845715917, level removed, on the barycentric clock (BTJD)."""
import glob,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from sunclock import corr
warnings.filterwarnings('ignore')
RA,DE,P,T0=149.962843,-66.075569,4.238316,3762.1097
S=(10,11,36,37,38,63,64,90)
def cube(s):
    h=fits.open(glob.glob(f'd/t/tic/{s}/*.fits')[0]);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float)
    g=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2))&(F.sum((1,2))>0);t,c,F=t[g],c[g],F[g]
    tc=t-c+corr(t-c+2457000,RA,DE);I=np.median(F,0);x,y=WCS(h[2].header).all_world2pix(RA,DE,0)
    bg=np.median(F[:,I<np.percentile(I,20)],1);return tc,F-bg[:,None,None],bg,float(x),float(y)
def flat(t,f,w=.6,skip=.06):
    """take out a local straight line from readings outside both eclipses"""
    ph=((t-T0)/P+.25)%.5-.25;out=abs(ph)>skip/2;q=np.full(len(f),np.nan)
    for i,a in enumerate(t):
        k=out&(abs(t-a)<w)
        if k.sum()>12 and (t[k]<a).sum()>4 and (t[k]>a).sum()>4:
            for _ in range(2):
                p=np.polyfit(t[k]-a,f[k],1);r=f[k]-np.polyval(p,t[k]-a);m=abs(r)<4*1.48*np.median(abs(r));k=np.flatnonzero(k)[m] if k.dtype==bool else k[m]
            q[i]=p[1]
    return f-q
def star(s,r=1.6):
    t,F,bg,x,y=cube(s);yy,xx=np.mgrid[:11,:11];m=np.hypot(xx-x,yy-y)<r;f=F[:,m].sum(1);g=bg<np.median(bg)+6*1.48*np.median(abs(bg-np.median(bg)));t,f=t[g],f[g];z=flat(t,f);k=np.isfinite(z);return t[k],z[k],m.sum(),np.median(f)
if __name__=='__main__':
    from multiprocessing import Pool
    for s,(t,z,n,l) in zip(S,Pool(8).imap(star,S)):
        c=np.round((t-T0)/P);ph=(t-T0)/P-c;o=(abs((ph+.25)%.5-.25)>.03);e=1.48*np.median(abs(z[o]));np.save(f'd/s{s}.npy',np.c_[t,z,np.full(len(t),e)])
        b=lambda c0,w=.0035:' '.join('%.0f'%np.median(z[abs((ph-c0+.5)%1-.5-a)<w]) if (abs((ph-c0+.5)%1-.5-a)<w).sum() else '-' for a in np.arange(-.021,.022,.007))
        q=abs(ph)<.006;print(s,len(t),'%.1f-%.1f'%(t[0],t[-1]),'light',round(l),'error %.1f'%e,'| main',b(0),'| half way',b(.5),'| main, even %.1f odd %.1f'%(np.median(z[q&(c%2==0)]),np.median(z[q&(c%2==1)])))
