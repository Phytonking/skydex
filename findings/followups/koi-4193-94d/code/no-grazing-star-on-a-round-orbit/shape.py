"""Shape of the average dip on a round orbit, with the darker edge of the star, for bodies of every size. Noise from the same average taken at 800 moments without dips."""
import numpy as np,sys;from lc import *;from multiprocessing import Pool
W=.62;HB=np.arange(-14.5,14.6,1.)/24
def clean(N,col):
    t,y,q=load(col);m=abs(phase(t))>.75*DUR;fr,a,_,_=waves(t[m],y[m],N);x=2*np.pi*np.outer(t-t[m].mean(),fr);F=np.hstack([np.cos(x),np.sin(x)]);return t,y-F@np.linalg.lstsq(F[m],y[m],rcond=None)[0]
def stack(t,r,c0):
    o=[]
    for n in range(-8,10):
        h=t-c0-n*P;k=abs(h)<W
        if k.sum()<50:continue
        h,v=h[k],r[k];w=abs(h)>.6*DUR
        if min((w&(h<0)).sum(),(w&(h>0)).sum())<10:continue
        v=v-np.polyval(np.polyfit(h[w],v[w],2),h);o.append([v[abs(h-b)<.5/24].mean() if (abs(h-b)<.5/24).any() else np.nan for b in HB])
    return np.nanmean(o,0)
U1,U2=.30,.25
rr=np.linspace(0,1,1501)[1:]-1/3000;mu=np.sqrt(1-rr**2);I=1-U1*(1-mu)-U2*(1-mu)**2;TOT=(2*np.pi*rr*I).sum()
def dark(z,k):     # share of light lost with centres z apart
    z=np.atleast_1d(z)[:,None];c=(rr**2+z**2-k*k)/(2*rr*np.maximum(z,1e-9));a=np.arccos(np.clip(c,-1,1));return (2*a*rr*I).sum(1)/TOT
ZG=np.linspace(0,2.,401)
def model(k,b,ar,t0,tab):
    f=np.linspace(-W,W,596);z=np.sqrt(b*b+(ar*np.sin(2*np.pi*(f-t0)/P))**2);d=-np.interp(z,ZG,tab,right=0)*1e6;s=np.convolve(d,np.ones(10)/10,'same');w=abs(f)>.6*DUR;s=s-np.polyval(np.polyfit(f[w],s[w],2),f);return np.array([s[abs(f-x)<.5/24].mean() for x in HB])
def one(a):
    N,col=a;t,r=clean(N,col);D=stack(t,r,T0);O=np.array([stack(t,r,T0+x) for x in np.linspace(1.3,P-1.3,800)]);C=np.cov(O.T);C=.9*C+.1*np.diag(np.diag(C));Ci=np.linalg.inv(C)
    K=np.r_[.022,.026,.03,.035,.04,.05,.06,.075,.09,.11,.15,.2,.25,.3,.4];res=[]
    for k in K:
        tab=dark(ZG,k);best=(1e9,)
        for ar in(41,43,45,47,49,51,53,55,57):
            pr=((ar-49.)/4.)**2
            for b in np.r_[np.linspace(0,.8,9),np.arange(.82,1+k,.01)]:
                for t0 in(-.06,-.04,-.02,0,.02,.04,.06):
                    m=model(k,b,ar,t0,tab) if t0==0 or True else 0;e=D-m;x=e@Ci@e+pr
                    if x<best[0]:best=(x,b,ar,t0)
        res.append((k,*best))
    zero=D@Ci@D;return a,D,np.sqrt(np.diag(C)),np.array(res),zero,(k,)
if __name__=='__main__':
    with Pool(4) as p:R=p.map(one,[(40,'PDCSAP_FLUX'),(80,'PDCSAP_FLUX'),(20,'PDCSAP_FLUX'),(40,'SAP_FLUX')],chunksize=1)
    for a,D,e,res,zero,_ in R:
        print('\n%d waves taken out, %s; no dip at all chi2 %.0f for %d points'%(*a,zero,len(D)))
        for k,x,b,ar,t0 in res:print('  body %.3f star radii = %.1f Earth = %.2f Suns: chi2 %.1f (+%.1f) track %.2f, orbit %.0f radii, middle %+.1f h'%(k,k*2.09*109.1,k*2.09,x,x-res[:,1].min(),b,ar,t0*24))
        if a==(80,'PDCSAP_FLUX'):
            np.savetxt('c_fold.csv',np.c_[HB*24,D,e],fmt='%.1f,%.0f,%.0f',header='hours,change ppm,error ppm',comments='');
            for nm,kk in(('c_small',res[res[:,1].argmin(),0]),('c_star',.15)):
                j=np.argmin(abs(res[:,0]-kk));k,x,b,ar,t0=res[j];np.savetxt(nm+'.csv',np.c_[HB*24,model(k,b,ar,t0,dark(ZG,k))],fmt='%.1f,%.0f',header='hours,change ppm',comments='')
