import sys,numpy as np,dip as D,real as R
from multiprocessing import Pool
if __name__=='__main__':
    F=np.arange(1/20.,1/5.,.5*R.ST/1870.) 
    for src in sys.argv[1:]:
        with Pool(9) as p: R.GG=[r[1:] for r in p.map(R.grid,[(src,s) for s in D.S],chunksize=1) if r]
        base=[tuple(g) for g in R.GG]
        for nm in ('real','inverted')+tuple('shift%d'%i for i in range(12)):
            g=np.random.default_rng(abs(hash(nm))%999 if 0 else (int(nm[5:]) if nm[:5]=='shift' else 0)); R.GG=base if nm[:5]!='shift' else [(s,a+g.uniform(-15,15),d,m) for s,a,d,m in base]
            with Pool(9) as p: o=max(p.map(R.blind,[(1/f,-1 if nm=='inverted' else 1) for f in np.array_split(F,180)],chunksize=2))
            print(src,nm,'best %.1f sigma at %.4f d'%o[:2],flush=True)
