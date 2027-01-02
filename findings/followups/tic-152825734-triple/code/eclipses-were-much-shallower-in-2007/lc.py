"""Own TESS brightness of the four stars in every sector (small aperture, sky removed), on the barycentric clock (BTJD)."""
import glob,os,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from sunclock import corr
warnings.filterwarnings('ignore')
POS={l.split()[0]:(float(l.split()[2]),float(l.split()[3])) for l in open('stars.txt')}
def one(a):
    n,s=a;ra,de=POS[n];h=fits.open(glob.glob(f'd/t/{n}/{s}/*.fits')[0]);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float)
    g=np.isfinite(t)&((np.array(d['QUALITY'])&~0x1000)==0)&np.isfinite(F).all((1,2))&(F.sum((1,2))>0);t,c,F=t[g],c[g],F[g]
    if len(t)<50:return n,s,0
    tc=t-c+corr(t-c+2457000,ra,de);I=np.median(F,0);x,y=WCS(h[2].header).all_world2pix(ra,de,0);yy,xx=np.mgrid[:9,:9];b=np.median(F[:,I<np.percentile(I,25)],1);m=np.hypot(xx-x,yy-y)<1.9;f=F[:,m].sum(1)-b*m.sum();k=b<np.median(b)+.03*np.median(f)/m.sum()*9+3*1.48*np.median(abs(b-np.median(b)))
    np.save(f'd/lc_{n}_{s}.npy',np.c_[tc,f/np.median(f),b][k]);return n,s,k.sum()
def cat(n):
    o=[]
    for f in sorted(glob.glob(f'd/lc_{n}_*.npy'),key=lambda f:int(f.split('_')[-1][:-4])):q=np.load(f);o.append((int(f.split('_')[-1][:-4]),q[:,0],q[:,1]))
    return o
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(n,int(s)) for n in POS for s in sorted(os.listdir(f'd/t/{n}'),key=int)]
    with Pool(3) as p:
        for r in p.imap(one,J):print(*r,end=' | ')
    print()
