import numpy as np,orb06 as O
from scipy.optimize import least_squares
from multiprocessing import Pool
Z=np.load('d/o_0.npy'); q0=Z[0,1:]; blk=(O.T/45).astype(int)*10+O.IS; U=np.unique(blk); I={b:np.flatnonzero(blk==b) for b in U}
def one(s):
    g=np.random.default_rng(s); k=np.concatenate([I[b] for b in g.choice(U,len(U))]); p=np.clip(q0+g.normal(0,.3,13)*O.XS,O.LO+1e-6,O.HI-1e-6)
    return least_squares(lambda v:O.res(v)[k],p,bounds=(O.LO,O.HI),x_scale=O.XS,loss='cauchy',f_scale=3,max_nfev=40).x
if __name__=='__main__':
    with Pool(9) as p: B=np.array(p.map(one,range(90),chunksize=1))
    np.save('d/boot6.npy',B)
    for i,n in enumerate(O.NM): print(n,'%.5g'%q0[i],'95%% %.5g to %.5g'%tuple(np.percentile(B[:,i],[2.5,97.5])))
    print('turn deg/yr %.2f to %.2f, years per turn %.0f to %.0f'%(*np.percentile(np.degrees(B[:,8]),[2.5,97.5]),*np.percentile(2*np.pi/B[:,8],[2.5,97.5]))); x=np.arange(-35,60,.02); S=[];N=[]
    for q in B:
        k=np.array([1 if v>.5 else 0 for v in [0]]); f=np.abs(O.cosi(q,x))<q[2]+q[3]; i0=np.argmin(abs(O.yr(x)-2020)); a=i0
        while a>0 and f[a]: a-=1
        b=i0
        while b<len(x)-1 and f[b]: b+=1
        S.append(O.yr(x[a]));N.append(O.yr(x[b]))
    print('present season: start %.1f (%.1f to %.1f), end %.1f (%.1f to %.1f)'%(np.median(S),*np.percentile(S,[2.5,97.5]),np.median(N),*np.percentile(N,[2.5,97.5])))
