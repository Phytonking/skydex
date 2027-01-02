"""Redrawn dates, shuffled dates, other outer periods."""
from outer import *
t,D=get('all');T=tpl('F5',55);W=KW*kepv(t);grp=np.cumsum(np.r_[0,np.diff(t)>1]);UG=np.unique(grp)
def boot(s):
    r=np.random.default_rng(s);w=np.bincount(r.integers(len(UG),size=len(UG)),minlength=len(UG))[grp].astype(float);return fit(t,D,T,W,wt=w,x0=(59,216,-37,-1.5))[0]
def shuf(s):
    r=np.random.default_rng(s);V=KW*kepv(UGt)[r.permutation(len(UG))][grp];x,c=fit(t,D,T,V,x0=(55,216,-40,0.));return c,x[3]
UGt=np.array([t[grp==g].mean() for g in UG])
if __name__=='__main__':
    x0,c0=fit(t,D,T,W,free=False);x,c=fit(t,D,T,W);sc=.769;print('real gain %.1f'%((c0-c)/sc),x.round(2))
    with Pool(7) as p:
        B=np.array(p.map(boot,range(48),1));S=np.array(p.map(shuf,range(60),1))
    for n,q in zip(('K1','K2','mean','w'),B.T):print('redrawn dates %s: %s'%(n,np.percentile(q,[50,16,84,2.5,97.5]).round(2)))
    print('w above 0 in',(B[:,3]>0).sum(),'of',len(B));g=(c0-S[:,0])/sc;print('shuffled dates: gain median %.1f, 95%% %.1f, highest %.1f; as good as real %d of %d'%(np.median(g),np.percentile(g,95),g.max(),(g>=(c0-c)/sc).sum(),len(g)))
