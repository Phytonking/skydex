"""Third star's mass from the eclipse times with real physics: light travel and pull both follow from the masses, ovalness, directions. For each mass: best misfit."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from kep import *
from lc import P
q0=np.linalg.qr(base('free')/SG[:,None])[0]
def model(P2,e,Tp,w,si,I,an,m3,M):
    Mt=M+m3;a=(Mt*(P2/365.25)**2)**(1/3)*m3/Mt*499.005/60*si;T=terms(t,P2,e,Tp,'LDE');K=P*1440/2/np.pi*m3/Mt*P/P2*(1-e*e)**-1.5
    return a*(T[:,0]*np.sin(w)+T[:,1]*np.cos(w))+K*(1.5*(I*I-1/3)*T[:,2]+.75*(1-I*I)*(T[:,3]*np.cos(an)+T[:,4]*np.sin(an)))
def c2(x,e,m3,M):
    P2,Tp,w,si,I,an=x
    if not(85<P2<86.7 and 0<=si<=1 and 0<=I<=1):return 1e9
    r=(y-model(P2,e,Tp,w,si,I,an,m3,M))/SG;r=r-q0@(q0.T@r);return r@r
def job(a):
    e,m3,M=a;b=None;g=np.random.default_rng(3)
    for k in range(14):
        x=np.array([85.84,g.uniform(3791.5,3795.5),g.uniform(0,6.28),g.uniform(.3,.95),g.uniform(.1,.95),g.uniform(0,6.28)]);r=minimize(c2,x,args=(e,m3,M),method='Nelder-Mead',options=dict(initial_simplex=np.array([x]+[x+np.eye(6)[i]*d for i,d in enumerate((.1,.8,.7,-.2,-.1 if x[4]>.5 else .2,.7))]),maxiter=900,xatol=1e-3,fatol=.02))
        if b is None or r.fun<b.fun:b=r
    return a,b.fun,b.x
if __name__=='__main__':
    J=[(e,m,M) for M in(8.,) for e in(.3,.45,.6,.7) for m in(.3,.5,.7,1.,1.4,2.,3.,4.5)]+[(.6,m,M) for M in(5.,11.) for m in(.5,1.,2.,3.)]
    with Pool(9) as q:
        for (e,m,M),c,x in q.map(job,J,1):nod=4/3*(M+m)/m*x[0]**2/P*(1-e*e)**1.5/365.25;print('pair %.0f e %.2f third %.1f suns: misfit %.1f | P %.2f Tp %.1f sin i %.2f tilt between orbits %.0f deg | full turn %.0f yr / cos(tilt) = %.0f yr'%(M,e,m,c,x[0],x[1],x[3],np.degrees(np.arccos(x[4])),nod,nod/max(x[4],.02)),flush=True)
