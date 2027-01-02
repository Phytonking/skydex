"""Delays with no orbit assumed: one shift per stretch of time, main eclipses; then rival periods and places of closest approach."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize,minimize_scalar
from delay import *
B0=np.array([-2.03,2.6,3.82,.93])
ED=[(1200,1400),(1400,1560),(1560,1700),(1700,1800),(1900,2060),(2060,2200),(2300,2440),(2440,2560),(2640,2800),(2800,2930),(3000,3180),(3180,3300),(3350,3540),(3540,3700),(3700,4000)]
isT=BN>=3
def sh(a):
    k,x=a;k=k.astype(float)
    if (k*(SE==0)*(np.abs(DT)*1440<80)).sum()<4:return None
    g=np.arange(-30,30.1,1.);c=np.array([resid([d,0,x[2],x[3]],0*TT,mask=k) for d in g]);i=min(max(c.argmin(),1),len(g)-2);p=np.polyfit(g[i-1:i+2],c[i-1:i+2],2);w=g[c<c.min()+1.];return -p[1]/2/p[0],(w.max()-w.min())/2+.3,(k*(SE==0)*(np.abs(DT)*1440<80)).sum()
def kep(a):
    Po,e,f=a;X,Y=kepl(2*np.pi*(TT-786.6-f*Po)/Po,e);return Po,e,f,X,Y
def lin(a):
    """outer orbit with free direction and size at a fixed shape: three rounds of a linear step in zero, rate and two size constants"""
    Po,e,f,X,Y=kep(a);z=np.zeros(4);best=None
    def fun(z):return resid([z[0],z[1],B0[2],B0[3]],z[2]*X+z[3]*Y)
    r=minimize(fun,[-2,2.5,0,0],method='Powell',options=dict(maxiter=4,xtol=.05,ftol=1e-5));return Po,e,f,r.fun,*r.x
if __name__=='__main__':
    J=[((TT>a)&(TT<b)&~isT,B0) for a,b in ED]+[(BN==3,B0),(BN==4,B0)]
    with Pool(8) as p:
        R=p.map(sh,J,1)
        for l,r in zip([str(x) for x in ED]+['TESS 56','TESS 83'],R):
            m=np.mean(TT[BN==3]) if l=='TESS 56' else np.mean(TT[BN==4]) if l=='TESS 83' else sum(eval(l))/2
            if r:print('%-14s late %+.1f +- %.1f min (%d points) | Gaia x -2.15 + clock: %+.1f'%(l,*r,-2.15*delay(np.array([m]))[0]-2.03+2.6*(m-2800)/1000),flush=True)
        for nm,ms in(('ZTF only',(~isT).astype(float)),('main only',(SE==0).astype(float))):
            c0=fit(0*TT,B0,ms).fun;D=delay(TT);o=[(q,fit(q*D,B0,ms).fun-c0) for q in(-3,-2.15,-1,1,2.15,3)];print(nm,' '.join('q%+.2f:%+.1f'%v for v in o),flush=True)
