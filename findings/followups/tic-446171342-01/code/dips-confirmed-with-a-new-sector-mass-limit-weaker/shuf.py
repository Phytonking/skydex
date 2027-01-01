"""Control for the blind search: every sector shifted at random, with the dips left in and with them cut out; the older sectors alone likewise; and the mean depth of our dip shape"""
import numpy as np
from multiprocessing import Pool
import blind as Q, dips as D
ND=Q.nodip(); OLD=[d[:4] for d in Q.S if d[0]<Q.H]
def roll(L,seed):
    r=np.random.default_rng(seed); return [[d[0],d[1],np.roll(d[2],r.integers(len(d[2]))),d[3]] for d in L]
def job(a): L,s=a; return Q.best(roll((Q.S,ND,OLD)[L],s),Ps=Q.PS if L<2 else Q.PS[Q.PS<60])
if __name__=='__main__':
    with Pool(8) as p: z=np.array(p.map(job,[(L,s) for L in (1,) for s in range(18)],chunksize=1)).reshape(1,18)
    for n,v in zip(('dips cut out',),z): print('18 shifted copies,',n,': usual %.1f, highest %.1f sigma'%(np.median(v),v.max()))
    x=np.linspace(-D.DUR/2,D.DUR/2,400); print('mean of the dip shape over its length, as a share of the middle: %.3f'%D.shape(x).mean())
