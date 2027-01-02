"""Chance tests. (b) Gaia positions shuffled among passes: how often is the gain at the TESS orbit as large, and at any period; (c) one sector left out; (d) one kind of eclipse only."""
import numpy as np,pickle,sys
from multiprocessing import Pool
import kep
from escan import *
rng=np.random.default_rng(1)
ORB=(85.84,.6,3793.6)
def best(a):
    P0,mask,yy,kind=a;q=np.linalg.qr(base('free')[mask][:,base('free')[mask].any(0)]/SG[mask,None])[0];R=yy[mask]/SG[mask];R=R-q@(q.T@R);o=(1e9,)
    for e in(.45,.6,.75):
        for P2 in P0+np.arange(-.5,.51,.1):
            for Tp in np.arange(3790.5,3797,1.):
                X=terms(t[mask],P2,e,Tp,kind)/SG[mask,None];X=X-q@(q.T@X);u,s,_=np.linalg.svd(X,full_matrices=False);u=u[:,s>1e-5*s[0]];c=R@R-((u.T@R)**2).sum()
                if c<o[0]:o=(c,P2,e,Tp)
    return o
def sh(s):
    r=np.random.default_rng(s);i=np.where(OK)[0];p=pfit(XX,DD[:,3],DD[:,4])[0];m=XX@p;y2=m.copy();j=r.permutation(i);y2[i]=m[i]+(DD[j,3]-m[j]);z=np.linalg.lstsq(XX*(WW*OK)[:,None],y2*WW*OK,rcond=None)[0];c0=(((y2-XX@z)*WW*OK)**2).sum();return c0-pos(*ORB,y=y2)
def shscan(s):
    """highest gain of shuffled positions over all periods 20-1500 d, same e and round orbit"""
    r=np.random.default_rng(s);i=np.where(OK)[0];p=pfit(XX,DD[:,3],DD[:,4])[0];m=XX@p;y2=m.copy();j=r.permutation(i);y2[i]=m[i]+(DD[j,3]-m[j]);z=np.linalg.lstsq(XX*(WW*OK)[:,None],y2*WW*OK,rcond=None)[0];c0=(((y2-XX@z)*WW*OK)**2).sum();return c0-min(pos(P,0.,0.,y=y2) for P in 1/np.arange(1/1500,1/20,1/9000.))
if __name__=='__main__':
    real=pos0-pos(*ORB);print('Gaia positions: gain at the TESS orbit %.1f'%real)
    with Pool(9) as q:
        g=np.array(q.map(sh,range(5000),50));print('(b) shuffled passes: median %.1f, 99%% %.1f, as large as real %d of 5000'%(np.median(g),np.percentile(g,99),(g>=real).sum()))
        circ=pos0-min(pos(P,0.,0.) for P in 1/np.arange(1/1500,1/20,1/9000.));h=np.array(q.map(shscan,range(300),4));print('    highest gain at ANY period, round orbit: real %.1f, shuffled median %.1f 95%% %.1f, as large %d of 300'%(circ,np.median(h),np.percentile(h,95),(h>=circ).sum()),flush=True)
        al=(76.55,85.84,97.5,112.9)
        K=[('all',np.ones(len(y),bool))]+[('without sector %d'%s,S!=s) for s in np.unique(S)]+[('second eclipses only',J==1),('main eclipses only',J==0)]
        J_=[(p,m,y,'LDE') for n,m in K for p in al];R=q.map(best,J_,1)
        for i,(n,m) in enumerate(K):print('(c)' if 'sector' in n else '(d)',n,'points %d |'%m.sum(),'  '.join('%.1f d: %.1f'%(al[k],R[4*i+k][0]) for k in range(4)),flush=True)
