"""Third star of TIC 198487336 in the Gaia DR4 positions: straight path, parallax and one Kepler orbit (period, ovalness, closest approach scanned; four size constants free)."""
import sys,numpy as np
from ap import load,base
from scipy.optimize import minimize
def kepl(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(20):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
class S:
    def __init__(s,D):
        s.D=D;s.t=(D[:,0]+7.5)*365.25-1802.5;s.X=base(D);s.s,s.c=np.sin(D[:,1]),np.cos(D[:,1]);s.y=D[:,3];s.e=D[:,4]
    def A(s,x):
        if x is None:return s.X
        a,b=kepl(2*np.pi*(s.t-x[2])/x[0],x[1]);return np.c_[s.X,s.s*a,s.s*b,s.c*a,s.c*b]
    def lin(s,x,n,y=None,ok=None):
        y=s.y if y is None else y;A=s.A(x);w=1/np.hypot(s.e,n)*(1 if ok is None else ok);z=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];return z,y-A@z,w
    def lnl(s,x,n,y=None,ok=None):
        z,r,w=s.lin(x,n,y,ok);ok=np.ones(len(r)) if ok is None else ok;return ((r*w)**2).sum()+2*(np.log(np.hypot(s.e,n))*ok).sum()
    def best(s,x0,y=None,ok=None,n0=.02):
        f=lambda q:1e9 if not(0<=q[1]<.93 and q[3]>1e-4) else s.lnl(q[:3],q[3],y,ok)
        o=None
        for e in(.1,.45):
            for f0 in np.arange(0,1,.25):
                q=np.array([x0,e,1000+f0*x0,n0]);r=minimize(f,q,method='Nelder-Mead',options=dict(initial_simplex=np.array([q,q+[x0*.01,0,0,0],q+[0,.15,0,0],q+[0,0,x0*.1,0],q+[0,0,0,.01]]),maxiter=900,xatol=1e-4,fatol=1e-3))
                if o is None or r.fun<o.fun:o=r
        return o.x,o.fun
def elements(z):
    B,G,A,F=z[5],z[6],z[7],z[8]   # s=sin: east (B,G); c=cos: north (A,F)
    u=(A*A+B*B+F*F+G*G)/2;v=A*G-B*F;a=np.sqrt(u+np.sqrt(max(u*u-v*v,0)));i=np.degrees(np.arccos(np.clip(v/a**2,-1,1)));p=np.arctan2(B-F,A+G);q=np.arctan2(-B-F,A-G);w=np.degrees((p+q)/2)%360;O=np.degrees((p-q)/2)%360
    if O>180:O-=180;w=(w+180)%360
    return a,i,w,O
if __name__=='__main__':
    D=load('X','d/tic');s=S(D);n0=minimize(lambda q:s.lnl(None,abs(q[0])+1e-4),[.1],method='Nelder-Mead');print('passes',len(D),'no orbit: extra scatter %.3f mas, -2lnL %.1f'%(abs(n0.x[0]),n0.fun))
    x,c=s.best(2500.);z,r,w=s.lin(x[:3],x[3]);print('orbit: P %.1f e %.3f Tp %.1f extra scatter %.4f mas -2lnL %.1f | parallax %.3f pm %.3f %.3f | half axis %.3f mas i %.1f w %.1f node %.1f'%(*x,c,z[2],z[3],z[4],*elements(z)))
    print('largest leftovers / error',np.round(np.sort(abs(r*w))[-6:],1))
    rng=np.random.default_rng(1);B=[]
    for k in range(60):
        y=s.y-r+rng.normal(size=len(r))*np.hypot(s.e,x[3]);f=lambda q:1e9 if not(0<=q[1]<.93 and q[3]>1e-4) else s.lnl(q[:3],q[3],y);q=x.copy();m=minimize(f,q,method='Nelder-Mead',options=dict(initial_simplex=np.array([q,q+[6,0,0,0],q+[0,.05,0,0],q+[0,0,15,0],q+[0,0,0,.01]]),maxiter=500)).x;zz=s.lin(m[:3],m[3],y)[0];B.append([*m[:3],zz[2],*elements(zz)])
    B=np.array(B);print('redraws, spread: P %.1f e %.3f Tp %.0f parallax %.3f axis %.3f i %.1f w %.1f node %.1f'%tuple(1.48*np.median(abs(B-np.median(B,0)),0)))
    P_=1/np.arange(1/6000,1/25,1/12000.);Z=[]
    for P in P_:Z.append(min(s.lnl((P,e,1000+f*P),.05) for e in(0.,.4) for f in((0,) if e==0 else np.arange(0,1,.2))))
    Z=np.array(Z);o=[]
    for i in np.argsort(Z):
        if all(abs(1/P_[i]-1/P_[j])>1/2500 for j in o):o.append(i)
        if len(o)==7:break
    print('other periods (extra scatter held at 0.03):',' '.join('%.1f:%.1f'%(P_[i],Z[i]-Z.min()) for i in o))
