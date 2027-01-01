"""One cleaned light curve: time (BTJD, sun-corrected), relative light, error, sector."""
import glob,numpy as np
from astropy.io import fits
def load(skip=()):
    T=[]
    for f in sorted(glob.glob('d/lc/*.fits')):
        s=int(f.split('/')[-1][:3]);h=fits.open(f);d=h[1].data;n=d.columns.names
        if s in skip:continue
        y=d['PDCSAP_FLUX'] if 'PDCSAP_FLUX' in n else d['SAP_FLUX'];q=d['QUALITY'];t=np.array(d['TIME'],float);y=np.array(y,float);m=np.isfinite(t)&np.isfinite(y)&((q&~512)==0);t,y=t[m],y[m];dt=np.median(np.diff(t))
        g=np.r_[0,np.where(np.diff(t)>.5)[0]+1,len(t)]
        for a,b in zip(g[:-1],g[1:]):
            if b-a<.7/dt:continue
            x,z=t[a:b],y[a:b]/np.median(y[a:b]);k=max(1,int(round(10/1440/dt)));
            # slow changes out: running mean of 1 day by low-order Legendre terms
            n_=max(2,int((x[-1]-x[0])/1.));u=2*(x-x[0])/(x[-1]-x[0])-1;A=np.polynomial.legendre.legvander(u,n_)
            w=np.ones(len(x),bool)
            for _ in range(3):c=np.linalg.lstsq(A[w],z[w],rcond=None)[0];r=z-A@c;w=abs(r)<5*1.48*np.median(abs(r-np.median(r)))
            x,r=x[w],r[w]
            # 10-minute bins for short exposures
            if k>1:i=np.floor((x-x[0])/(10/1440)).astype(int);c=np.bincount(i);o=c>=k*.5;x=np.bincount(i,x)[o]/c[o];r=np.bincount(i,r)[o]/c[o]
            T.append(np.c_[x,r,np.full(len(x),s),np.full(len(x),max(dt,10/1440) if k>1 else dt)])
    return np.vstack(T)
if __name__=='__main__':
    D=load();np.save('lc.npy',D);print(len(D),D[0,0],D[-1,0])
    for s in np.unique(D[:,2]):m=D[:,2]==s;print(int(s),m.sum(),'%.0f ppm'%(1e6*D[m,1].std()),'%.2f min'%(1440*D[m,3][0]),end=' | ')
