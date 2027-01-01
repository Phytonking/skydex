"""Orbit of Gaia DR3 1483103545054564736 (no orbit in Gaia's list): long periods only, passes drawn again at random."""
import csv,numpy as np
from multiprocessing import Pool
from orbit import reduce_epochs,fit
csv.field_size_limit(10**9);T='1483103545054564736';ST=[(P/365.25,e,p*P/365.25) for P in(900,1400,2000,2800) for e in(.1,.6) for p in(0,.25,.5,.75)]
d=reduce_epochs(list(csv.DictReader(open(f'd/ea/{T}.csv'))))
def f(s):
    r=np.random.default_rng(s);n=len(d['y']);c=np.bincount(r.integers(0,n,n),minlength=n) if s else np.ones(n,int);m=c>0;b=fit({q:v[m] for q,v in d.items()},np.sqrt(c[m])/d['s'][m],starts=ST);return b['P']*365.25,b['e'],b['a0'],b['plx'],b['fm'],b['chi2']
if __name__=='__main__':
    with Pool(9) as p:R=np.array(p.map(f,range(91),chunksize=2))
    print('best P %.0f e %.2f size %.2f parallax %.3f f(M) %.3f chi2 %.1f'%tuple(R[0]));B=R[1:];q=lambda x:'%.2f (%.2f to %.2f)'%tuple(np.nanpercentile(x,[50,16,84]));print('period',q(B[:,0]),'size mas',q(B[:,2]),'parallax',q(B[:,3]))
    g=B[:,4];g=g[np.isfinite(g)&(g>0)];m=np.ones(len(g))
    for _ in range(300):m=(g*(.75+m)**2)**(1/3)
    print('dark companion for 0.75 Suns:',q(m),'95%% %.2f to %.2f'%tuple(np.percentile(m,[2.5,97.5])))
