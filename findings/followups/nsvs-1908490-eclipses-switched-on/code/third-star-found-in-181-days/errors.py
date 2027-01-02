"""Errors by redrawing visits, passes and TESS blocks; shuffled Gaia brightness; masses; full turn of the pair's orbit; dates for observers. Round outer orbit."""
import three
from three import *
import joint as J,gaia,sys
def roundfit(wt=None,wa=None,wb=None):
    G=np.arange(178.5,183.6,.2);o=[]
    YB0,SB0=J.YB.copy(),J.SB.copy()
    J.SB[:]=.2 if wb is None else .2/np.sqrt(np.maximum(wb,1e-6))
    aw=three.AW.copy()
    if wa is not None:three.AW=aw*np.sqrt(wa)
    try:
        for g in G:o.append(J.ofit((g,1e-4,0.),wt=wt)+three.pos(g,1e-6,1500.))
        i=int(np.argmin(o));i=min(max(i,1),len(G)-2);a=np.polyfit(G[i-1:i+2],o[i-1:i+2],2);g=-a[1]/2/a[0];r=J.ofit((g,1e-4,0.),wt=wt,full=True);c,z=three.pos(g,1e-6,1500.,True)
    finally:J.SB[:]=SB0;three.AW=aw
    M=np.array([[z[7],z[8]],[z[5],z[6]]]);U,S,V=np.linalg.svd(M);d=r[1][2:];A=np.hypot(*d);far=(r[5]+g*np.arctan2(d[1],d[0])/2/np.pi);far=1500+(far-1500)%g;return g,A,far,S[0],S[1],np.degrees(np.arccos(min(1,S[1]/S[0]))),z[2],r[1][0],r[1][1]
def boot(s):
    R=np.random.default_rng(s);w=lambda n:np.bincount(R.integers(n,size=n),minlength=n).astype(float);b=np.zeros(len(TB))
    for k in(TB<3000,TB>3000):b[k]=w(k.sum())
    return roundfit(w(len(t)),w(len(at)),b)
Z0=ofit((181.,1e-4,0.),useT=False,full=True)
def steady_res():
    b=gaia.fit(None,ok=OK,useT=False,full=True);T,d,L=setup(np.c_[np.ones(len(t)),(t-1500)/1000]@b[1]);return L@b[4],f-L@b[4],abs(d)
GS=1/np.arange(1/1000,1/60,1/9000.)
def gain(fl):
    sv=gaia.f;gaia.f=fl
    try:c0=gaia.fit(None,ok=OK,useT=False);z=[gaia.fit(g,ok=OK,useT=False) for g in GS];i=int(np.argmin(z));return c0-z[i],GS[i]
    finally:gaia.f=sv
def shuf(s):
    R=np.random.default_rng(s);m,r,d=steady_res();o=np.argsort(d+1e-9*R.random(len(d)));y=m.copy()
    for k in np.array_split(o,6):y[k]+=r[k][R.permutation(len(k))]
    return gain(y)
def third(fm,M):
    m=1.
    for _ in range(300):m=(fm*(M+m)**2)**(1/3)
    return m
if __name__=='__main__':
    b=roundfit();names=('period','size min','farthest day','half axis mas','other axis mas','tilt','parallax','start','period error')
    with Pool(9) as q:B=np.array(q.map(boot,range(45),1));S=np.array(q.map(shuf,range(120),1))
    for i,n in enumerate(names):print('%s %.3f +- %.3f'%(n,b[i],B[:,i].std()),'(16-84%% %.3f to %.3f)'%tuple(np.percentile(B[:,i],[16,84])))
    g=gain(gaia.f);print('Gaia brightness alone, 60-1000 d: best gain %.1f at %.1f d; shuffled: median %.1f, 95%% %.1f, highest %.1f; as good %d of %d'%(*g,np.median(S[:,0]),np.percentile(S[:,0],95),S[:,0].max(),(S[:,0]>=g[0]).sum(),len(S)))
    a=b[1]/(499.005/60);fm=a**3/(b[0]/365.25)**2;print('a sin i %.3f au, mass function %.3f suns, swing %.1f km/s'%(a,fm,2*np.pi*a*149597870.7/b[0]/86400))
    for M in(8,12,16,20):
        for i in(90,60):m=third(fm/np.sin(np.radians(i))**3,M);print('pair %d suns, tilt %d: third star %.1f suns; full turn of the pair about %.0f years / cos(angle)'%(M,i,m,4/3*(M+m)/m*b[0]**2/1.193639/365.25),'| distance of third star %.2f au'%((M+m)*(b[0]/365.25)**2)**(1/3))
    print('clock: lateness(day) = %.3f %+.3f*(day-1500)/1000 + %.2f*cos(2pi(day-%.1f)/%.2f) min, day = BJD-2457000'%(b[7],b[8],b[1],b[2],b[0]))
    from astropy.time import Time
    for k in range(18,28):
        d=b[2]+k/2*b[0];
        if 3654<d<4080:print('eclipses most',('late','early')[k%2],'around',Time(d+2457000,format='jd').iso[:10])
