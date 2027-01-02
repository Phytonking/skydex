"""Extra date-to-date scatter in the real spectra, against made-up spectra with a known extra scatter."""
from outer import *
from share import fake
from multiprocessing import Pool
def gain(t,D,a=.535):
    F=Twin(t,D,a);c,x,_=F.best();sc2=c/sum(len(d[0]) for d in D);r=dates(F,x);return (c-F.solve(*r[1],dv=r[2]))/sc2,x,r[2],r[3]
def one(a):
    j,seed=a;t,D=data();F=Twin(t,D);c,x,_=F.best();rng=np.random.default_rng(seed);g=gain(t,fake(t,D,F,x,rng.normal(0,j,len(t)),rng,np.sqrt(c/sum(len(d[0]) for d in D))));return g[0],*g[1]
if __name__=='__main__':
    t,D=data();r=gain(t,D);print('real gain with every date free %.0f'%r[0]);d=r[2]
    for i in range(len(t)-1):
        if t[i+1]-t[i]<.3:print('same-day pairs %.2f: %+.1f and %+.1f (+- %.1f, %.1f)'%(t[i],d[i],d[i+1],r[3][i],r[3][i+1]))
    with Pool(7) as p:
        for j in(0,6,10,15):q=np.array(p.map(one,[(j,i) for i in range(21)],1));print('extra scatter',j,'km/s: gain median %.0f, %.0f to %.0f'%(np.median(q[:,0]),q[:,0].min(),q[:,0].max()),'| K1 %.1f +- %.1f K2 %.1f +- %.1f'%(q[:,1].mean(),q[:,1].std(),q[:,2].mean(),q[:,2].std()),flush=True)
