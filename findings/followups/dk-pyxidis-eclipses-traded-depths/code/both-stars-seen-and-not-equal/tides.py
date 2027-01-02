"""Errors of the eclipse fit with unequal stars (eclipses redrawn), what changes for the past and the future, and the strength of the tides."""
from sizes import *
from dk import mass
def one(a):
    k,s=a;w=None if s<0 else np.bincount(np.random.default_rng(s).integers(len(UG),size=len(UG)),minlength=len(UG)).astype(float);return a,*fit({7:k},w)
def when(p):
    ys=np.arange(1940,2330,2.);d=years(p,ys);v=[int(y) for y,x in zip(ys,d) if x[1]<.002 and y>2030];b=[int(y) for y,x in zip(ys,d) if x[0]<.002 and y<2000];return 'first eclipse absent until %s, second absent %s to %s'%(b[-1] if b else '-',v[0],v[-1])
if __name__=='__main__':
    KK=[.6,.65,1.,1.3]
    with Pool(3) as q:R=q.map(one,[(k,s) for k in KK for s in range(-1,40)],3)
    for k in KK:
        p=[r[1] for r in R if r[0]==(k,-1)][0];B=np.array([r[1] for r in R if r[0][0]==k and r[0][1]>=0]);l=B[:,8]/(1-B[:,8]);rB=p[6]/(1+k);rA=p[6]-rB;print('size ratio %.2f: turn %.3f +- %.3f deg/yr, tilt %.1f +- %.1f, light B/A %.2f +- %.2f, sizes %.3f %.3f'%(k,np.degrees(p[4]),np.degrees(B[:,4]).std(),np.degrees(np.arccos(p[5])),np.degrees(np.arccos(B[:,5])).std(),p[8]/(1-p[8]),l.std(),rA,rB),'|',when(p),'| 1991.2: %.3f %.3f'%tuple(years(p,[1991.2])[0]))
    D=[R[[r[0] for r in R].index((.65,s))][2]-R[[r[0] for r in R].index((1.,s))][2] for s in range(40)];print('misfit ratio 0.65 minus equal: %.1f +- %.1f'%(np.mean(D),np.std(D)))
    for u in(.15,.35):
        for k in(.65,1.):p,c=fit({7:k},None,u);print('edge darkening %.2f ratio %.2f turn %.3f misfit %.1f light %.2f'%(u,k,np.degrees(p[4]),c,p[8]/(1-p[8])))
    f=lambda a,b,ma,mb:a**5*mb/ma+b**5*ma/mb
    for n,KA,KB in(('free spectra',162.7,131.1),('shared spectrum',152.,133.7),('B-star template 5',154.,117.),('equal stars of the entry',139.5,139.5)):
        a,b=mass(KA,KB,.325,.26);A=4.208*PER**(2/3)*(a+b)**(1/3);print('%s: masses A %.1f B %.1f, distance %.1f solar radii, sizes A %.1f B %.1f, tides against equal stars of the same total %.2f'%(n,a,b,A,.116*A,.179*A,f(.116,.179,a,b)/f(.15,.15,1,1)))
