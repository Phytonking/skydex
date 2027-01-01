"""Are even dips really deeper than odd ones? Every dip alone, random splits, other apertures and trends, empty places, and the speeds at twice the period"""
import csv,numpy as np,fit as F
from multiprocessing import Pool
K,B,RH=.0303,.50,1.06; P=1.742570
def each(S,T):
    o=[]; g2=np.array([1e-6,.015,.025,.0313,.04,.05])
    for g in S: c=np.array([F.chi([g],T,P,k,B,RH,.36,.24) for k in g2]); q=np.polyfit(g2**2,c,2); o.append((g['n'],g['s'],-q[1]/2/q[0]*1e6,1e6/np.sqrt(q[0])))
    return np.array(o)
def diff(o):
    w=1/o[:,3]**2; e=o[:,0]%2==0; a,b=[(o[k,2]*w[k]).sum()/w[k].sum() for k in (e,~e)]; return a-b,np.sqrt(1/w[e].sum()+1/w[~e].sum())
def job(a):
    ap,deg,half,f=a; T=F.T00; F.T00=T+F.P0*f
    try: return a,each(F.segs(ap,deg=deg,half=half),F.T00)
    finally: F.T00=T
if __name__=='__main__':
    J=[(ap,d,h,0.) for ap in F.L_AP for d,h in ((2,.25),(1,.18))]+[('small',2,.25,f) for f in np.r_[.19:.38:9j,.62:.81:9j]]
    with Pool(9) as p: O=p.map(job,J,chunksize=1)
    for a,o in O[:6]: d=diff(o); print(a[:3],'even minus odd %.0f +- %.0f ppm'%d)
    o=O[0][1]; d0=diff(o)[0]; w=1/o[:,3]**2; m=(o[:,2]*w).sum()/w.sum(); print('single dips about one depth: chi2 %.1f for %d'%(((o[:,2]-m)**2*w).sum(),len(o)-1))
    r=np.random.default_rng(1); N=20000; n=0
    for _ in range(N): q=o.copy(); q[:,0]=r.permutation(o[:,0]); n+=abs(diff(q)[0])>=abs(d0)
    print('random splits as far apart: %d of %d'%(n,N)); print('by sector:',' '.join('s%d %.0f+-%.0f'%(s,*diff(o[o[:,1]==s])) for s in np.unique(o[:,1])))
    x=np.array([diff(o)[0] for a,o in O[6:]]); print('18 empty places: even minus odd mean %.0f scatter %.0f largest %.0f'%(x.mean(),x.std(ddof=1),np.abs(x).max()))
