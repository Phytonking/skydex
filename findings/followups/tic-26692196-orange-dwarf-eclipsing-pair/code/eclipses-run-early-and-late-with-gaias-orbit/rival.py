"""Rival outer orbits. The misfit of every single eclipse is tabulated against its delay (shape and depths held at the best values), so any orbit can be tried quickly."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from delay import *
from outer import S as Sky,load,elements
X0=np.array([-2.03,2.6,3.82,.93]);G=Sky(load('X','d/tic'))
_,_,dep=resid(X0,-2.15*delay(TT),True);DEP={(b,s):d for b,s,d in dep}
_,r0,_=resid(X0,-2.15*delay(TT),True)
g=np.arange(-45,45.1,1.);NN=np.round((TT-T0)/P*2).astype(int)
AMP=np.array([DEP.get((b,int(s)),0) for b,s in zip(BN,SE)])
base=FF-(-AMP)*np.exp(-(abs(DT*1440+2.15*delay(TT)+2.03-2.6*(TT-2800)/1000)/np.exp(X0[2]))**np.exp(X0[3]))
lev=np.zeros(len(TT))
for i in range(len(Q)):
    for s in(0,1):
        j=(ID==i)&(SE==s)
        if j.sum():lev[j]=np.median(base[j])
def table():
    U=np.unique(NN);T=np.array([TT[NN==n].mean() for n in U]);C=np.zeros((len(U),len(g)))
    for k,d in enumerate(g):
        m=lev-AMP*np.exp(-(abs(DT*1440-d)/np.exp(X0[2]))**np.exp(X0[3]));r=(FF-m)/SG;c=18*(np.sqrt(1+r*r/9)-1);C[:,k]=np.bincount(np.searchsorted(U,NN),c)
    return U,T,C
U,T,C=table();I=np.arange(len(T));u=(T-2800)/1000
def mis(d,Cx=None):
    Cx=C if Cx is None else Cx;x=np.clip(d+45,0,89.99);i=x.astype(int);f=x-i;return (Cx[I,i]*(1-f)+Cx[I,i+1]*f).sum()
def free(cols,Cx=None,z0=None):
    """zero, rate and any number of amplitudes"""
    A=np.c_[np.ones(len(T)),u,*cols] if len(cols) else np.c_[np.ones(len(T)),u];b=None
    for s in([-2.,2.5]+[0]*len(cols),)+(([-2.,2.5]+[4.]*len(cols),[-2.,2.5]+[-4.]*len(cols)) if len(cols) else ()):
        r=minimize(lambda z:mis(A@z,Cx),s,method='Nelder-Mead',options=dict(maxiter=400,xatol=.02,fatol=.02))
        if b is None or r.fun<b.fun:b=r
    return b
N0=free([]).fun
def one(a):
    Po,e,f,w=a;X,Y=kepl(2*np.pi*(T-f*Po)/Po,e)
    if w is not None:return N0-free([X*np.sin(w)+Y*np.cos(w)]).fun
    return N0-free([X,Y]).fun
if __name__=='__main__':
    b=free([delay(T)]);print('eclipses',len(T),'| Gaia orbit: q %.2f gain %.1f'%(b.x[2],N0-b.fun))
    E,W=GA['e'],GA['w'];rg=np.random.default_rng(4)
    with Pool(9) as p:
        # 1. Gaia's own shape and period, wrong place in the orbit
        fs=np.arange(0,1,.04);R=np.array(p.map(one,[(GA['P'],E,(GA['Tp']/GA['P']+f)%1,W) for f in fs],1));print('same orbit, closest approach moved by (share of the period): gain',' '.join('%.2f:%.0f'%v for v in zip(fs,R)))
        # 2. random orbits with size free
        J=[(np.exp(rg.uniform(np.log(150),np.log(3000))),rg.uniform(0,.85),rg.uniform(),rg.uniform(0,2*np.pi)) for _ in range(1800)];R=np.array(p.map(one,J,20));g0=N0-b.fun;print('random orbits with free size: as good as Gaia in %d of %d; highest %.1f, median %.1f'%((R>=g0).sum(),len(R),R.max(),np.median(R)));print('   the best:',' '.join('%.0f d %.0f;'%(J[i][0],R[i]) for i in np.argsort(-R)[:8]))
        # 3. period search with circles
        Po=1/np.arange(1/3000,1/120,1/25000);R=np.array(p.map(one,[(x,0.,0.,None) for x in Po],8));o=[]
        for i in np.argsort(-R):
            if all(abs(1/Po[i]-1/Po[k])>1/5000 for k in o):o.append(i)
            if len(o)==8:break
        print('circles, free direction and size:',' '.join('%.0f d %.0f;'%(Po[i],R[i]) for i in o))
