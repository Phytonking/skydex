"""Chance test for the eclipse times: the wander inside the sectors is kept, but sectors 12, 39, 66 are moved to random dates (up to 130 days either way), so any true period is destroyed. Best fit over all periods 55-200 d."""
import numpy as np
from multiprocessing import Pool
from kep import *
U=np.unique(S);q0=np.linalg.qr(base('free')/SG[:,None])[0];r0=y/SG;r0=r0-q0@(q0.T@r0)
PG=1/np.arange(1/200,1/55,1/9000.)
# table of the pull + light terms against phase, per e; linear interpolation
PH=np.linspace(0,1,2001);TB={e:terms(PH,1.,e,0.,'LDE') for e in(.45,.6,.75)}
def best(seed):
    x=t.copy()
    if seed>=0:
        g=np.random.default_rng(seed)
        for s in(12,39,66):x[S==s]+=g.uniform(-130,130)
    o=(1e9,)
    for e in TB:
        for P2 in PG:
            for f in np.arange(0,1,1/36):
                u=((x/P2+f)%1)*2000;i=u.astype(int);w=(u-i)[:,None];X=(TB[e][i]*(1-w)+TB[e][np.minimum(i+1,2000)]*w)/SG[:,None];X=X-q0@(q0.T@X);N=X.T@X;N[np.diag_indices(5)]*=1+1e-7;b=X.T@r0
                c=r0@r0-b@np.linalg.solve(N,b)
                if c<o[0]:o=(c,P2,e)
    return o
if __name__=='__main__':
    print('periods',len(PG),'real',best(-1),flush=True)
    with Pool(9) as q:
        R=[]
        for r in q.imap_unordered(best,range(200),1):R.append(r[0])
    R=np.array(R);print('sectors at random dates: misfit median %.1f, lowest 5%% %.1f, lowest %.1f; as good as real %d of %d'%(np.median(R),np.percentile(R,5),R.min(),(R<=best(-1)[0]).sum(),len(R)))
