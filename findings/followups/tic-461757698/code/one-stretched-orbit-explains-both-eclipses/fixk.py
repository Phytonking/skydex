"""Misfit of the spectra when the two speeds are fixed; noise units corrected"""
import numpy as np,rv as R
from multiprocessing import Pool
from scipy.optimize import least_squares
def f(a):
    k,neg,sh=a; S=R.S0 if sh is None else np.random.default_rng(sh).permutation(R.S0); K=k*neg; z=lambda v:R.res(np.r_[K,K,v],S,R.ALL); r=least_squares(z,R.BEST[2:],bounds=(R.LO[2:],R.HI[2:]),x_scale=R.XS[2:],loss='soft_l1',f_scale=3,max_nfev=12); return k*neg,sh,2*r.cost
if __name__=='__main__':
    J=[(k,1,None) for k in (0,20,40,50,59,70,80,90,110)]+[(59,1,s) for s in range(36)]
    with Pool(9) as p: O=p.map(f,J,chunksize=1)
    c2=np.median(R.CH)**2
    for k,s,c in O[:9]: print('K1=K2=%d misfit %.1f, in true noise units above best %.1f'%(k,c,(c-min(o[2] for o in O[:9]))/c2))
    v=np.array([o[2] for o in O[9:]]); print('K=59 with 36 shuffled date orders: best %.1f median %.1f; as good as real: %d'%(v.min(),np.median(v),(v<=O[4][2]).sum()))
