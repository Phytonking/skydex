"""Eccentric-orbit period search in Gaia's single speeds of TIC 237201620 (plus the 4.7-year motion), with shuffled dates."""
import numpy as np,sys
from per import *
from scipy.optimize import least_squares
def nu(M,e):
    E=M+e*np.sin(M)
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
EG=(0,.2,.4,.6);PH=np.arange(0,1,1/24)
TAB={}
mg=np.linspace(0,1,721)
for x in EG:n=nu(2*np.pi*((mg+.5)%1-.5),x);TAB[x]=(np.cos(n),np.sin(n))
def job(a):
    f0,f1,seed=a;vv,ee=v,e;T=t
    if seed:i=np.random.default_rng(seed).permutation(len(t));vv,ee=v[i],e[i]
    Q=np.linalg.qr(np.array([1+0*t,W]).T/ee[:,None])[0];q=vv/ee;q=q-Q@(Q.T@q);best=(1e9,)
    for f in np.arange(f0,f1,.1/np.ptp(t)):
        for x in EG:
            m=((f*T[None]+PH[:,None])%1)*720;k=np.rint(m).astype(int);c=TAB[x][0][k]/ee;s=TAB[x][1][k]/ee;c=c-c@Q@Q.T;s=s-s@Q@Q.T
            cc,ss,cs=(c*c).sum(1),(s*s).sum(1),(c*s).sum(1);a_,b_=c@q,s@q;g=(a_**2*ss-2*a_*b_*cs+b_**2*cc)/(cc*ss-cs**2+1e-9);i=g.argmax();z=q@q-g[i]
            if z<best[0]:best=(z,1/f,x,PH[i])
    return best
def orbit(p,T=None):
    T=t if T is None else T;P,x,w,T0,K,g,KW=p;return K*(np.cos(nu(2*np.pi*(((T-T0)/P+.5)%1-.5),x)+w)+x*np.cos(w))+g
if __name__=='__main__':
    E=np.linspace(1/300,2.6,46)
    with Pool(9) as p:R=p.map(job,[(a,b,s) for s in range(6) for a,b in zip(E[:-1],E[1:])],chunksize=3)
    for s in range(6):print(s,[tuple(np.round(x,4)) for x in sorted(R[s*45:s*45+45])[:5]])
    b=sorted(R[:45])[0]
    for P0 in(b[1],14.6727):
        fu=lambda p:(orbit(p)+p[6]*W-v)/e
        r=min((least_squares(fu,[P0,x,w,t.mean()+d,35,-25,5],x_scale=[.01,.1,.3,1,5,5,5],bounds=([0,0,-9,-1e5,0,-99,-99],[400,.95,9,1e5,150,99,99])) for x in(.1,.4) for w in(0,1.5,3,4.5) for d in np.arange(0,P0,P0/5)),key=lambda r:r.cost)
        print('P %.5f e %.3f w %.2f T %.2f K %.1f g %.1f KW %.1f'%tuple(r.x),'chi2',2*r.cost,np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))));np.save('ecc.npy',r.x)
        print(np.round(((t-r.x[3])/r.x[0])%1,2),np.round(r.fun,1))
