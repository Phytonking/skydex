"""Where in the TESS image do the waves come from? Every pixel's strength at a given set of frequencies; centre of the map against the star's place."""
import glob,numpy as np,warnings
from astropy.io import fits
from astropy.wcs import WCS
from lc import RA,DE
warnings.filterwarnings('ignore')
SETS={'1.0428 d (0.959,1.918,2.877,3.836)':[.959,1.918,2.877,3.836],'0.583/d':[.583],'orbit 0.1665,0.333':[.16654,.33307]}
for s in(18,57,58,77,84,85):
    f=glob.glob(f'd/tc/{s}/*.fits')[0];h=fits.open(f);d=h[1].data;t=np.array(d['TIME'],float);F=np.array(d['FLUX'],float);g=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2));t,F=t[g],F[g];F=F-np.median(F.reshape(len(F),-1)[:,np.median(F,0).ravel()<np.percentile(np.median(F,0),15)],1)[:,None,None]
    m=np.floor(t/.0417).astype(int);u=np.unique(m);F=np.array([F[m==k].mean(0) for k in u]);t=np.array([t[m==k].mean() for k in u]);w=WCS(h[2].header);x,y=[float(v) for v in w.all_world2pix(RA,DE,0)];br=np.searchsorted(t,t[np.where(np.diff(t)>.4)[0]]+.1);N=np.eye(len(br)+1)[np.searchsorted(br,np.arange(len(t)),side='right')];T=np.c_[N,N*((t-t.mean())/10)[:,None]]
    allf=[.959,1.918,2.877,3.836,.583,.16654,.33307];X=np.c_[T]+0.;X=np.c_[X,np.concatenate([np.c_[np.cos(2*np.pi*q*t),np.sin(2*np.pi*q*t)] for q in allf],1)];Y=F.reshape(len(F),-1);ok=np.ones(len(t),bool)
    for _ in range(3):c=np.linalg.lstsq(X[ok],Y[ok],rcond=None)[0];r=(Y-X@c)[:,60];ok=abs(r)<4*1.48*np.median(abs(r))
    nt=T.shape[1];I=np.median(F,0);yy,xx=np.mgrid[:11,:11];print('sector',s,'star at %.2f %.2f'%(x,y),end=' | ')
    near=np.hypot(xx-x,yy-y)<3.1;b=I*near;print('light centre %.2f %.2f'%((b*xx).sum()/b.sum(),(b*yy).sum()/b.sum()),end=' | ')
    ref=c[:,np.argmax((I*near).ravel())]
    for k,v in SETS.items():
        o=np.zeros((11,11))
        for q in v:
            j=nt+2*allf.index(q);a=c[j:j+2].reshape(2,11,11);p=(a*near).sum((1,2));p/=np.hypot(*p);o+=np.tensordot(p,a,1)     # part in step with the whole
        o=o*near;print(k,'centre %.2f %.2f'%((o*xx).sum()/o.sum(),(o*yy).sum()/o.sum()),end=' | ')
    print()
