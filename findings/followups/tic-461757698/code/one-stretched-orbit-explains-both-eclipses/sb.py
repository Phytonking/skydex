"""Search for two moving stars in 17 weak spectra (stacking) for the orbit shape of the eclipses"""
import sys,numpy as np,lines as L
from multiprocessing import Pool
ec,es=map(float,sys.argv[1:3]); D=L.load(); t=np.array([d[0] for d in D]); s=L.shape(t,ec,es); U={w:L.curves(D,w) for w in (12,18,25)}
def f(a): w,s=a; b,Z=L.scan((U[w],s,0)); return b,Z[0,0],Z
if __name__=='__main__':
    r=np.random.default_rng(3); J=[(w,s) for w in U]+[(18,r.permutation(s)) for _ in range(24)]
    with Pool(9) as p: O=p.map(f,J,chunksize=1)
    for (w,_),(b,z,Z) in zip(J[:3],O[:3]): print('width',w,'gain %.0f K1 %d K2 %d system %d strengths %.2f %.2f'%b,'no motion %.0f'%z)
    g=sorted(o[0][0]-o[1] for o in O[3:]); print('gain from motion: real %.0f; 24 shuffles median %.0f best %.0f'%(O[1][0][0]-O[1][1],np.median(g),g[-1]))
    Z=O[1][2]; print('K within 9 of best:',[(int(L.KS[i]),int(L.KS[j])) for i,j in np.argwhere(Z>Z.max()-9)])
