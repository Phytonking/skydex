"""The same shuffled copies after the fitted dips were taken out of the light first: pure noise of this star"""
import numpy as np,blind as Q
from multiprocessing import Pool
import bump_free as F
def one(seed):
    r=np.random.default_rng(seed); D=[]
    for (s,c,g,sg) in F.S: k=r.integers(len(g)); D.append([s,c,np.roll(g,k),sg])
    return Q.best(D)
if __name__=='__main__':
    print('no shift, dips taken out: %.1f sigma'%Q.best(F.S))
    with Pool(9) as p: N=np.array(p.map(one,range(135),chunksize=3))
    print('135 shuffled copies without the dips: median %.1f, highest %.1f'%(np.median(N),N.max()))
