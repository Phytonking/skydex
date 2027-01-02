"""Orbit of the pair with a drifting middle speed (straight, then bent, then bent twice): is a third body pulling? Labels of a visit free. Ends with the comparison with the eclipses."""
from rv import load,nu,conj,T0,P0,PH2
import numpy as np
from scipy.optimize import least_squares
D=load();n=len(D);U=(D[:,0]-950)/1000
def mod(x,t,nd):
    P,Tp,h,k,K1,K2=x[:6];e=np.hypot(h,k);w=np.arctan2(k,h);c=np.cos(nu(t,P,Tp,e)+w)+e*np.cos(w);u=(t-950)/1000;g=sum(x[6+i]*u**i for i in range(nd+1));return g+K1*c,g-K2*c
def order(x,Q,nd):a,b=mod(x,Q[:,0],nd);s=((Q[:,1]-a)**2+(Q[:,3]-b)**2)>((Q[:,3]-a)**2+(Q[:,1]-b)**2);Q=Q.copy();Q[s]=Q[s][:,[0,3,4,1,2]];return Q,s
def res(x,Q,nd,jit):a,b=mod(x,Q[:,0],nd);return np.r_[(Q[:,1]-a)/np.hypot(Q[:,2],jit),(Q[:,3]-b)/np.hypot(Q[:,4],jit)]
def fit(D,nd,jit=0.,x0=None,it=10):
    x=np.r_[[14.35094,2503.95,.45*np.cos(3.32),.45*np.sin(3.32),73,83,-10.6],np.zeros(nd)] if x0 is None else x0
    Q,s=order(x,D,nd)
    for _ in range(it):
        r=least_squares(res,x,args=(Q,nd,jit),x_scale=np.r_[1e-3,.1,.05,.05,3,3,3,np.full(nd,3.)],loss='soft_l1' if _<3 else 'linear');x=r.x;Q2,s2=order(x,D,nd)
        if _>3 and (s2==s).all():break
        Q,s=Q2,s2
    return x,2*r.cost,r,Q,s
def line(x):e=np.hypot(x[2],x[3]);return 'P %.5f e %.4f w1 %.2f K1 %.2f K2 %.2f drift terms %s'%(x[0],e,np.degrees(np.arctan2(x[3],x[2]))%360,x[4],x[5],np.round(x[6:],2))
if __name__=='__main__':
    for nd in range(4):
        x,c,r,Q,s=fit(D,nd);d=r.fun*np.r_[Q[:,2],Q[:,4]];print('drift of degree %d: chi2 %.1f (%d numbers, %d free) rms %.2f km/s worst %.1f |'%(nd,c,2*n,len(x),d.std(),abs(d).max()),line(x),'swapped',s.sum())
        t=conj(x);N=np.round((T0-t[0])/x[0]);a=[((q+N*x[0]-T0)/P0)%1 for q in t];C=np.linalg.pinv(r.jac.T@r.jac)*max(1,c/(2*n-len(x)));G=np.random.default_rng(1).multivariate_normal(x,C,300);L=np.array([[((q+N*g[0]-T0)/P0+.5)%1 for q in conj(g)] for g in G]);print('    line-ups at eclipse phase %.4f +- %.4f (star 2 behind) and %.4f +- %.4f (star 1 behind); eclipses at 0 and %.5f'%(a[1],L[:,1].std(),a[0],L[:,0].std(),PH2))
        # held at the eclipse period
    np.save('x3.npy',x);e=np.hypot(x[2],x[3])
