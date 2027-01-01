"""Ranges of sizes and orbit shape: 1-hour blocks of the folded TESS light, Gaia visits and ASAS-SN nights redrawn"""
import numpy as np,phot as F
from multiprocessing import Pool
Z=np.load('d/phot.npy'); p0=Z[0,1:]; off=0; G=[]
for d in F.D:
    b=np.floor(d[1]*(24 if d[0][0]=='T' else 1)).astype(int); G.append([off+np.flatnonzero(b==x) for x in np.unique(b)]); off+=len(d[1])
def one(s): r=np.random.default_rng(s); i=np.concatenate([g[k] for g in G for k in r.integers(0,len(g),len(g))]+[np.arange(off,off+4)]); return F.fit(p0+r.normal(0,.5,16)*F.XS,i,14)[1]
if __name__=='__main__':
    with Pool(9) as p: B=np.array(p.map(one,range(63),chunksize=1))
    np.save('d/pboot.npy',B); e=np.hypot(B[:,5],B[:,6]); w=np.degrees(np.arctan2(B[:,6],B[:,5])); q=B[:,3]/B[:,2]
    for n,v in (('P',B[:,1]),('tA',B[:,0]),('e',e),('w',w),('r1+r2',B[:,2]+B[:,3]),('r1',B[:,2]),('r2',B[:,3]),('r2/r1',q),('incl',np.degrees(np.arccos(B[:,4]))),('light ratio T',B[:,8]*q*q),('surface T',B[:,8]),('surface G',B[:,9]),('surface V',B[:,10])): print(n,'%.5f 95%% %.5f to %.5f'%(np.median(v),*np.percentile(v,[2.5,97.5])))
