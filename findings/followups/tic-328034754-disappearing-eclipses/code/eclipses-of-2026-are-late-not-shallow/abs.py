"""Brightness of the star and its bright neighbour in one wide circle, in electrons per second (not divided by the level), so that the light lost in eclipse can be compared between sectors."""
import glob,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from sunclock import corr
warnings.filterwarnings('ignore');RA,DE=331.381375,55.568
def load(s,R=2.6):
    h=fits.open(glob.glob(f'd/t/tic/{s}/*.fits')[0]);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float);Q=np.array(d['QUALITY'])
    g=np.isfinite(t)&((Q&~0x1000)==0)&np.isfinite(F).all((1,2))&(F.sum((1,2))>0);t,c,F=t[g],c[g],F[g];t=t-c+corr(t-c+2457000,RA,DE)
    I=np.median(F,0);x,y=WCS(h[2].header).all_world2pix(RA,DE,0);yy,xx=np.mgrid[:9,:9];b=np.median(F[:,I<np.percentile(I,20)],1);m=np.hypot(xx-x,yy-y)<R;return t,F[:,m].sum(1)-b*m.sum(),b,F,m
if __name__=='__main__':
    for s in(16,17,56,57,76,77,83,84):
        t,f,b,F,m=load(s);n=max(1,int(round(.1/np.median(np.diff(t)))));k=len(t)//n*n;T=t[:k].reshape(-1,n).mean(1);Y=np.median(f[:k].reshape(-1,n),1);B=np.median(b[:k].reshape(-1,n),1);L=np.median(Y);print(s,len(t),'%.2f-%.2f'%(t[0],t[-1]),'level %.0f'%L,'sky %.0f'%np.median(b))
        tr=np.array([np.median(Y[abs(T-a)<2.]) for a in T]);d=Y-np.array([np.percentile(Y[abs(T-a)<1.5],70) for a in T])
        print('   low:',' '.join('%.2f:%.0f'%(a,v) for a,v,q in zip(T,d,B) if v<-3.5*1.48*np.median(abs(d-np.median(d)))))
