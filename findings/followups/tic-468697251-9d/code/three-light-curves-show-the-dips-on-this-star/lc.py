"""TESS light of TIC 468697251 from raw cutouts, 10-minute points, all sectors including 78 (not used by the entry). Sky and jitter taken out with far pixels; star's own waves stay in."""
import glob,re,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import warnings; warnings.filterwarnings('ignore')
RA,DE=19.515099,76.694459; mad=lambda v:1.4826*np.median(np.abs(v-np.median(v)))
def one(f,bin=144,r=2.6):
    s=int(re.search(r'tc_p_(\d+)',f)[1]); h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0); x0,y0=WCS(h[2].header).all_world2pix(RA,DE,0); t,F=t[ok],F[ok]
    if len(t)<100: return s,None
    u,i=np.unique(np.floor(t*bin).astype(int),return_inverse=True); n=np.bincount(i); ny,nx=F.shape[1:]; C=np.array([np.bincount(i,F[:,a,b]) for a in range(ny) for b in range(nx)]).T/n[:,None]; T=np.bincount(i,t)/n
    yy,xx=np.mgrid[:ny,:nx]; R=np.hypot(xx-x0,yy-y0).ravel(); m=np.median(C,0); on=m>1; far=(R>5)&on&(m<np.percentile(m[(R>5)&on],40)); sky=np.median(C[:,far],1); ap=(R<r)&on; y=C[:,ap].sum(1)-sky*ap.sum(); w=C[:,ap]-sky[:,None]; cx=(w*xx.ravel()[ap]).sum(1)/y; cy=(w*yy.ravel()[ap]).sum(1)/y; dt=np.median(np.diff(T))
    k=(np.abs(sky-np.median(sky))<8*mad(sky)+20)&(np.abs(cx-np.median(cx))<.15)&(np.abs(cy-np.median(cy))<.15)
    return s,T[k],y[k]/np.median(y[k]),sky[k],cx[k],cy[k],float(x0),float(y0)
files=sorted(glob.glob('d/tc_p_*/*.fits'),key=lambda f:int(re.search(r'tc_p_(\d+)',f)[1]))
if __name__=='__main__':
    P,T0=9.25598,2835.641
    for f in files:
        z=one(f)
        if z[1] is None: print('S%d nothing'%z[0]); continue
        s,T,y,sky,cx,cy,x0,y0=z; n=np.arange(np.ceil((T[0]-T0)/P),np.floor((T[-1]-T0)/P)+1); print('S%d points %d, BTJD %.1f-%.1f, wave %.2f%%, point noise %.0f ppm, star at pixel %.1f %.1f, sky %.0f; predicted dips'%(s,len(T),T[0],T[-1],100*(np.percentile(y,97)-np.percentile(y,3)),1e6*mad(np.diff(y))/2**.5,x0,y0,np.median(sky)),' '.join('%.2f (%d points)'%(T0+P*c,(np.abs(T-T0-P*c)<.065).sum()) for c in n)); np.savez('d/own_%d.npz'%s,t=T,y=y,sky=sky,cx=cx,cy=cy)
