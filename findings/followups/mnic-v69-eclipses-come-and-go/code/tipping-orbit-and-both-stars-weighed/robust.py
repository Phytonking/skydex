"""Masses: redrawn dates, halves, other light shares."""
from twin import *
from multiprocessing import Pool
def one(a):
    l,ix,sh,sm=a;t,D=data();F=Twin(t[ix],[D[i] for i in ix],sh,sm);c,x,e=F.best();return l,c,x,mass(*x)
if __name__=='__main__':
    t,D=data();n=len(t);al=np.arange(n);ph=((t-T0)/P)%1;g=np.cumsum(np.r_[0,np.diff(t)>.5]);U=np.unique(g)
    J=[('all',al,.535,1000.),('light 0.50',al,.50,1000.),('light 0.60',al,.60,1000.),('less smooth',al,.535,200.),('smoother',al,.535,5000.),('first half',al[:17],.535,1000.),('second half',al[17:],.535,1000.),('strong spectra only',np.array([i for i in al if np.median(D[i][1])>4.5]),.535,1000.),('without phase 0.94-0.97',al[(ph<.94)],.535,1000.)]
    for s in range(60):r=np.random.default_rng(s).choice(U,len(U));J.append(('boot',np.concatenate([al[g==k] for k in r]),.535,1000.))
    with Pool(4) as p:R=p.map(one,J,2)
    for l,c,x,m in R[:9]:print('%-24s K1 %.1f K2 %.1f masses %.2f %.2f'%(l,*x,*m))
    B=np.array([[*x,*m,m[0]+m[1],m[1]/m[0]] for l,c,x,m in R[9:]]);print('redrawn dates (%d sets, %d visits): median, 16%%, 84%%'%(len(B),len(U)));
    for l,c in zip(('K1','K2','m1','m2','total','ratio'),B.T):print('  ',l,np.percentile(c,[50,16,84]).round(2))
