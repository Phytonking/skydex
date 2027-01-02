"""Third-star orbit refined around the periods the grid likes; continuous in period, ovalness, closest approach."""
import numpy as np,sys
from multiprocessing import Pool
from scipy.optimize import minimize
from kep import *
def c2(x,mode,kind,yy=y,full=False):
    P2,le,Tp=x;e=1/(1+np.exp(-le))
    if not 15<P2<400 or e>.96:return 1e9
    B=base(mode);X=np.c_[B,terms(t,P2,e,Tp,kind)]/SG[:,None];c=np.linalg.lstsq(X,yy/SG,rcond=1e-9)[0];r=yy/SG-X@c;return (r@r,c[B.shape[1]:],r) if full else r@r
def go(a):
    P2,e,Tp,mode,kind=a;b=None
    for de in(0,-1.):
        r=minimize(c2,[P2,np.log(e/(1-e))+de,Tp],args=(mode,kind),method='Nelder-Mead',options=dict(initial_simplex=[[P2,np.log(e/(1-e))+de,Tp],[P2+.3,np.log(e/(1-e))+de,Tp],[P2,np.log(e/(1-e))+de+.5,Tp],[P2,np.log(e/(1-e))+de,Tp+1.5]],maxiter=700,xatol=1e-4,fatol=.01))
        if b is None or r.fun<b.fun:b=r
    return a,b.x,b.fun
if __name__=='__main__':
    ST=[(85.97,.7,3793.),(85.97,.7,3794.5),(76.57,.7,3793.),(98.01,.8,3793.),(69.36,.4,3795.3),(113.04,.5,3902.3),(81.,.7,3793.),(91.5,.7,3793.),(63.1,.3,3795.),(114.4,.7,3793.),(68.64,.7,3793.)]
    with Pool(9) as p:
        for mode in('free','mfree','one'):
            for kind in('L','D','LD','DE'):
                R=sorted(p.map(go,[s+(mode,kind) for s in ST],1),key=lambda r:r[2]);o=[]
                for a,x,c in R:
                    if all(abs(x[0]-w[0])>.5 for w in o):
                        o.append(x);k=c2(x,mode,kind,full=True)[1];print('%s %s %.1f: P %.2f e %.3f Tp %.2f sizes %s'%(mode,kind,c,x[0],1/(1+np.exp(-x[1])),x[2],np.round(k,2)),end=' ; ')
                    if len(o)==4:break
                print(flush=True)
