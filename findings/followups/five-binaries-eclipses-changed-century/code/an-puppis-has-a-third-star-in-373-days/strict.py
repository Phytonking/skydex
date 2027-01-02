"""Strict test: period, ovalness, closest approach AND direction of the orbit are all taken from the Gaia positions alone; the eclipse times may only choose size (plus or minus), clock rate, zero and gap."""
import numpy as np
from joint import *
from outer import kepl
a=fa(None).x;za=G.lin(a[:3],a[3])[0];el=elements(za);w0=np.radians(el[2]);si=np.sin(np.radians(el[1]))
def shape(x,w,t):
    X,Y=kepl(2*np.pi*(t-x[2])/x[0],x[1]);return X*np.sin(w)+Y*np.cos(w)   # line of sight, orbit of half axis 1
def one(y,sh):
    w=1/J.e;A=np.c_[np.ones(len(J.t)),(J.t-3500)/1000,J.h,sh];z=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];return (((y-A@z)*w)**2).sum(),z[3]
sh=shape(a,w0,J.t);c,k=one(J.y,sh);ps=el[0]/za[2]*si;w=1/J.e;A=np.c_[np.ones(len(J.t)),(J.t-3500)/1000,J.h,sh]
ek=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))[3,3]**.5
print('Gaia alone: P %.1f e %.2f Tp %.0f w %.0f i %.0f -> expects a swing of half height %.2f min (%.3f au); times measure %+.2f +- %.2f min; chi2 %.1f for %d, without orbit %.1f'%(*a[:3],el[2],el[1],ps*499.005/60,ps,k,ek*max(1,(c/10)**.5),c,len(J.y)-4,J.chi(None)))
g=np.random.default_rng(5);n={0:0,1:0};m={0:0,1:0};N=20000
for q in range(N):
    d={s:g.normal()*2.5 for s in(7,34,88)};z=q%2
    if z:d.update({s:g.normal()*2.5 for s in(108,109,110,111)})
    else:
        u,v=g.normal()*2.5,g.normal()*2.;d.update({s:u+v*(i-1.5)/1.5 for i,s in enumerate((108,109,110,111))})
    y=np.array([d[int(s)] for s in L[:,4]])+g.normal(size=len(L))*J.e;cc,kk=one(y,sh);f=cc<=c;n[z]+=f;m[z]+=f and .7<abs(kk)/(ps*499.005/60)<1.43
print('random swings as good: every sector random %d, 108-111 on a slide %d, of %d each; with a size within 30%% of Gaia\'s: %d and %d'%(n[1],n[0],N//2,m[1],m[0]))
# same test with the Gaia orbit in wrong places: other periods' best orbits
for P0 in(53.3,62.9,94.5,126.5,300.,335.,441.5,500.):
    r=min((minimize(lambda q:G.lnl((q[0],q[1],q[2]),.0562) if abs(q[0]/P0-1)<.02 and 0<=q[1]<.8 else 1e9,[P0,e,2500+f*P0],method='Nelder-Mead',options=dict(maxiter=400)) for e in(.05,.3) for f in(0,.25,.5,.75)),key=lambda r:r.fun);zz=G.lin(r.x,.0562)[0];e2=elements(zz);cc,kk=one(J.y,shape(r.x,np.radians(e2[2]),J.t));print('   rival orbit %.1f d: times chi2 %.0f'%(r.x[0],cc))
