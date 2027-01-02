"""Best swings, blind checks, and errors from redrawn spectra."""
from fast import *
from scipy.optimize import minimize
import sys
grp=np.cumsum(np.r_[0,np.diff(t)>1]);UG=np.unique(grp)
def best(s,f0,x0,step):
    sim=np.array([x0]+[np.array(x0)+np.eye(len(x0))[i]*step[i] for i in range(len(x0))]);r=minimize(lambda q:-f0(s,q),x0,method='Nelder-Mead',options=dict(initial_simplex=sim,xatol=.02,fatol=.02,maxiter=1500));return -r.fun,r.x
f3=lambda s,q:s.gain(vA(q[0],q[1],q[2]/100,G0+q[3]))[0]/SC
SC=.713;X0=[48,20,0,0];ST=[6,6,3,3]
def boot(a):
    seed,n,b,sel=a
    if sel is None:rng=np.random.default_rng(seed);g=rng.choice(UG,len(UG));sel=np.concatenate([np.where(grp==x)[0] for x in g])
    Lb=prep(D,list(sel));s=Tab(tpl(n,b),Lb,sel);r=best(s,f3,X0,ST);return r[0],r[1],s.gain(vA(r[1][0],r[1][1],r[1][2]/100,G0+r[1][3]))[1]
def orbvel(KP,e,w,T,P2=418.0497):return KP*kep(t,P2,e,w,T)
if __name__=='__main__':
    L=prep(D);T=Tab(tpl('F5',25),L)
    c,x=best(T,f3,X0,ST);g=T.gain(vA(x[0],x[1],x[2]/100,G0+x[3]));print('best: gain %.1f KA %.1f KP %.1f phase shift %.3f turns, systemic speed %.1f (giant %.1f), share of the light %.3f +- %.3f'%(c,x[0],x[1],x[2]/100,G0+x[3],G0,g[1],g[2]*SC**.5))
    for lab,m in(('pair at rest (KP=0)',0),('linked as the entry predicts (KP=24.8)',24.8),('moves with the giant (KP=-28.4)',-28.36)):
        r=best(T,lambda s,q:f3(s,[q[0],m,q[1],q[2]]),[48,0,0],[6,3,3]);print('  ',lab,'gain %.1f'%r[0],np.round(r[1],1))
    print('blind turn of the 2.5-d orbit (KA 48, KP best):',' '.join('%.2f:%.0f'%(p,f3(T,[x[0],x[1],p*100,x[3]])) for p in np.arange(0,1,.0833)))
    Pw=418.0497;e=.59312;w=np.radians(282.366);Tp=807.308
    o=[];
    for d in np.arange(0,1,.0833):o.append((d,max(T.gain(G0+x[3]-k*kep(t,Pw,e,w,Tp+d*Pw)-x[0]*S)[0]/SC for k in np.arange(0,70,3.))))
    print('blind turn of the 418-d orbit (KP 0 to 70):',' '.join('%.2f:%.0f'%p for p in o))
    o=[(v,max(T.gain(vA(a,b,0,v))[0]/SC for a in(40,48,56) for b in range(0,49,6))) for v in range(-74,47,10)];print('blind systemic speed:',' '.join('%d:%.0f'%p for p in o))
    # the rival orbit of the eclipse clock: e 0.83, 233 deg; its date and size free
    def riv(s,q,e,w):return s.gain(G0+q[2]-orbvel(q[1],e,np.radians(w),q[3]*10)-q[0]*S)[0]/SC
    for lab,e_,w_ in(('Gaia shape',.59312,282.366),('rival shape',.83,233.)):
        r=max((best(T,lambda s,q:riv(s,q,e_,w_),[48,20,0,tt],[6,6,3,3]) for tt in(70,80.7,91)),key=lambda r:r[0]);print('  ',lab,'size and date free: gain %.1f'%r[0],'KA %.1f KP %.1f systemic %+.1f periastron day %.0f'%(r[1][0],r[1][1],r[1][2],r[1][3]*10))
