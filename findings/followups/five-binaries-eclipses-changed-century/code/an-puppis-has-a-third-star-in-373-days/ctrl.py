"""Blank tests for the two halves of the case."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from joint import *
x=np.load('best.npy');c0,zt,rt=J.chi(x,full=True);E0=J.chi(None)
def phases(y,P):  # best chi2 of the times at this period, oval allowed
    return min((J.chi((P,e,2500+f*P),y),e,2500+f*P) for e in(0.,.2,.4,.6) for f in((0,) if e==0 else np.arange(12)/12))
def rnd(k):
    """each sector gets its own random delay shared by the two kinds of eclipse; 108-111 move together in two ways"""
    g=np.random.default_rng(k);d={s:g.normal()*2.5 for s in(7,34,88)};
    if k%2:d.update({s:g.normal()*2.5 for s in(108,109,110,111)})
    else:
        a,b=g.normal()*2.5,g.normal()*2.;d.update({s:a+b*(i-1.5)/1.5 for i,s in enumerate((108,109,110,111))})
    y=np.array([d[int(s)] for s in L[:,4]])+g.normal(size=len(L))*J.e;return k%2,J.chi(None,y),phases(y,x[0])[0]
def blank(k):
    g=np.random.default_rng(k);n=.0724;z,r,w=G.lin(None,n);y=G.y-r+g.normal(size=len(r))*np.hypot(G.e,n);a=minimize(lambda q:G.lnl(None,abs(q[0])+1e-4,y),[.07],method='Nelder-Mead').fun;return a-fa(y).fun
def shuf(k):
    g=np.random.default_rng(1000+k);z,r,w=G.lin(None,.0724);p=g.permutation(len(r));y=G.y-r+r[p];a=minimize(lambda q:G.lnl(None,abs(q[0])+1e-4,y),[.07],method='Nelder-Mead').fun;return a-fa(y).fun
if __name__=='__main__':
    with Pool(9) as p:
        R=np.array(p.map(rnd,range(4000),50));B=np.array(p.map(blank,range(90),2));S_=np.array(p.map(shuf,range(90),2))
    now=phases(J.y,x[0])[0];print('times at %.1f d: chi2 %.1f (coarse grid) from %.1f'%(x[0],now,E0))
    for m,n in((1,'every sector random'),(0,'108-111 on a straight slide')):
        q=R[R[:,0]==m];print('  random swings, %s: as good a fit in %d of %d; median chi2 %.0f -> %.0f'%(n,(q[:,2]<=now).sum(),len(q),np.median(q[:,1]),np.median(q[:,2])))
    print('positions, gain of an orbit of 330-410 d: AN Pup 176.2 | blank sets: median %.1f highest %.1f | leftovers shuffled: median %.1f highest %.1f'%(np.median(B),B.max(),np.median(S_),S_.max()))
    t=G.t;h=np.median(t)
    for nm,k in(('first half',t<h),('second half',t>=h),('odd passes',np.arange(len(t))%2==0),('even passes',np.arange(len(t))%2==1)):
        ok=k.astype(float);f=lambda q:1e9 if not(okk(q) and q[3]>1e-4) else G.lnl(q[:3],q[3],None,ok)
        a=minimize(lambda q:G.lnl(None,abs(q[0])+1e-4,None,ok),[.07],method='Nelder-Mead').fun;b=go(f,st);z=G.lin(b.x[:3],b.x[3],None,ok)[0];print('  %-12s %d passes: gain %.1f P %.1f parallax %.3f half axis %.3f i %.0f w %.0f node %.0f'%(nm,k.sum(),a-b.fun,b.x[0],z[2],*elements(z)))
