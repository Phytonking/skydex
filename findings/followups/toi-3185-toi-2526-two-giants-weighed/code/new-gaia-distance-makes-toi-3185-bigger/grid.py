"""How well each star density fits the dips, with the path, size and light bending free"""
import numpy as np,fit as F
from cfg import C as Q,S as NS
from scipy.optimize import minimize
from multiprocessing import Pool
S=None
def job(a):
    ap,rho=a; global S
    S=F.segs(ap); b=(1e99,)
    for b0 in ((.5,.8,.9) if NS=='3185' else (.1,.4,.7)):
        def f(p): q=np.array([p[0]*.001,p[1]*3e-6,p[2]*.001,p[3]*.1,np.log(rho),p[4]*.07,p[5]*.07]); l=F.lp(q,S); return -l if np.isfinite(l) else 1e9
        x0=np.array([.5,1,Q['k']/.001,b0/.1,Q['U'][0]/.07,Q['U'][1]/.07]); sx=np.vstack([x0,x0+np.diag([1.,2,1.5,-1 if b0>.5 else 1,.8,.8])]); m=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=450,xatol=.02,fatol=.03,initial_simplex=sx)); x1=m.x; sx=np.vstack([x1,x1+np.diag([.5,1,.8,-.5 if x1[3]>.5 else .5,.5,.5])]); m=minimize(f,x1,method='Nelder-Mead',options=dict(maxiter=300,xatol=.02,fatol=.03,initial_simplex=sx))
        if m.fun<b[0]: b=(m.fun,m.x[2]*.001,m.x[3]*.1)
    return ap,rho,*b,F.duration(b[1],b[2],rho)
if __name__=='__main__':
    R=(.10,.12,.137,.16,.20,.25,.35,.5,.8) if NS=='3185' else (.20,.25,.30,.35,.40,.458,.52,.6)
    with Pool(4) as p: O=p.map(job,[(a,r) for a in ('small','large') for r in R],chunksize=1)
    for a in ('small','large'): m=min(o[2] for o in O if o[0]==a); [print(NS,a,'density %.3f: worse by %.1f in chi2, size ratio %.4f, track %.2f, %.2f h'%(o[1],2*(o[2]-m),*o[3:])) for o in O if o[0]==a]
