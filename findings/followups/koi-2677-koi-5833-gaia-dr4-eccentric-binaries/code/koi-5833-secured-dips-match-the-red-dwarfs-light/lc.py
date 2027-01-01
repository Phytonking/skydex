"""Kepler dips: every dip by itself, and the mean dip against time from its middle."""
import glob,numpy as np
from astropy.io import fits
S={'2677':('009958387',237.787237,196.97103,10.51),'5833':('010850327',440.171272,470.35369,12.22)}
def load(k):
    o=[]
    for f in sorted(glob.glob('d/kep/kplr%s*.fits'%k)):
        h=fits.open(f);d=h[1].data;m=(d['SAP_QUALITY']==0)&np.isfinite(d['PDCSAP_FLUX'])&np.isfinite(d['SAP_FLUX'])
        q=h[0].header['QUARTER'];o.append([(t,a/np.median(d['PDCSAP_FLUX'][m]),b/np.median(d['SAP_FLUX'][m]),q,x,y) for t,a,b,x,y in zip(d['TIME'][m],d['PDCSAP_FLUX'][m],d['SAP_FLUX'][m],d['MOM_CENTR1'][m]-d['POS_CORR1'][m],d['MOM_CENTR2'][m]-d['POS_CORR2'][m])])
    return np.array([r for q in o for r in q])
def flat(D,tc,T,win=1.6,deg=2,col=1):
    x=(D[:,0]-tc)*24;m=abs(x)<win*24;x=x[m];y=D[m,col];o=abs(x)>T*.5+1.5
    if o.sum()<20 or (~o).sum()<5:return None
    for _ in range(4):
        p=np.polyfit(x[o],y[o],deg);r=y-np.polyval(p,x);s=1.48*np.median(abs(r[o]-np.median(r[o])));o=o&(abs(r)<3.5*s)
    return x,r/np.polyval(p,x),s/np.sqrt(1-0*deg)
if __name__=='__main__':
    for n,(k,P,t0,T) in S.items():
        D=load(k);print(n,'points',len(D),'quarters',sorted(set(D[:,3].astype(int))))
        X=[]
        for c in range(-2,10):
            tc=t0+c*P
            r=flat(D,tc,T)
            if r is None:continue
            x,y,s=r;b=abs(x)<T*.35;X.append(np.c_[x,y,np.full(len(x),s),np.full(len(x),c)])
            print('  dip',c,'day %.2f'%tc,'depth %.0f +- %.0f ppm'%(-1e6*y[b].mean(),1e6*s/np.sqrt(b.sum())),'points',b.sum(),'noise %.0f'%(1e6*s))
        X=np.concatenate(X);np.save('dip%s.npy'%n,X)
        for a in np.arange(-12,12,1.):
            m=(X[:,0]>=a)&(X[:,0]<a+1);print('   %5.1f h %7.0f +- %.0f'%(a+.5,1e6*np.average(X[m,1]),1e6*X[m,2].mean()/np.sqrt(m.sum())))
