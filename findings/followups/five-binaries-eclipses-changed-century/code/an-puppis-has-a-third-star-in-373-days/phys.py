"""One true orbit for positions and times together (third star adds no light), for AN Pup, CW Vel and ASAS J065416. Unknowns: period, ovalness, closest approach, direction w, tilt i, node, size a (au), scatter; path, parallax and clock solved inside."""
import sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from strict4 import *
def model(n):
    D=load('X','d/'+n);G=Sky(D);L=sect(n);return G,L
def lnl(G,L,q,y=None,yt=None,full=False,jt=0.):
    P,e,Tp,w,i,O,a,sg=q;y=G.y if y is None else y;yt=L[:,1] if yt is None else yt
    X,Y=kepl(2*np.pi*(G.t-Tp)/P,e);cw,sw,cO,sO,ci=np.cos(w),np.sin(w),np.cos(O),np.sin(O),np.cos(i);no=(cw*cO-sw*sO*ci)*X+(-sw*cO-cw*sO*ci)*Y;ea=(cw*sO+sw*cO*ci)*X+(-sw*sO+cw*cO*ci)*Y
    A=G.X.copy();A[:,2]=A[:,2]+a*(ea*G.s+no*G.c);W=1/np.hypot(G.e,sg);z=np.linalg.lstsq(A*W[:,None],y*W,rcond=None)[0];r=y-A@z
    B=np.c_[np.ones(len(L)),(L[:,0]-3000)/1000,L[:,3]];d=a*np.sin(i)*499.005/60*shape((P,e,Tp),w,L[:,0]);v=1/np.hypot(L[:,2],jt);u=np.linalg.lstsq(B*v[:,None],(yt-d)*v,rcond=None)[0];rt=yt-d-B@u
    c1=((r*W)**2).sum()-2*np.log(W).sum();c2=((rt*v)**2).sum()
    return c1+c2 if not full else (c1,c2,z,r,rt,u,d)
def go(G,L,q0,y=None,yt=None,jt=0.,it=6000):
    lo=lambda q:1e9 if not(0<=q[1]<.9 and q[7]>1e-4 and q[6]>0 and 0<q[4]<np.pi and abs(q[0]/q0[0]-1)<.15) else lnl(G,L,q,y,yt,jt=jt)
    q=np.array(q0,float)
    for _ in range(3):r=minimize(lo,q,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([q,q+np.diag([q[0]*.006,.05,q[0]*.04,.2,.1,.1,q[6]*.1,.008])]),maxiter=it//3,xatol=1e-4,fatol=1e-3,adaptive=True));q=r.x
    return r
def red(a):
    n,q,jt,k=a;G,L=model(n);c1,c2,z,r,rt,u,d=lnl(G,L,q,full=True,jt=jt);g=np.random.default_rng(k);y=G.y-r+g.normal(size=len(r))*np.hypot(G.e,q[7]);yt=L[:,1]-rt+g.normal(size=len(L))*np.hypot(L[:,2],jt);b=go(G,L,q,y,yt,jt,1500);return [*b.x,lnl(G,L,b.x,y,yt,True,jt)[2][2]]
def start(a):
    n,jt,sgn,e,k=a;G,L=model(n);f=fitp(G,OUT[n],e).x if k==0 else None;f=f if f is not None else fitp(G,OUT[n],E0[n]).x;z=G.lin(f[:3],f[3])[0];el=elements(z);q=[f[0],f[1],f[2],np.radians(el[2])+np.pi*sgn,np.radians(el[1]),np.radians(el[3])+np.pi*sgn,el[0]/z[2],f[3]]
    if k:q[0]*=1+.01*k;q[2]+=q[0]*.03*k
    return sgn,go(G,L,q,jt=jt)
if __name__=='__main__':
    K=np.load('best.npy')
    with Pool(9) as p:
        for n,jt in(('an',.15),('cw',.3),('as',.3)):
            G,L=model(n);R=p.map(start,[(n,jt,s,e,k) for s in(0,1) for e in(.1,.5) for k in(0,-1,1,2,-2)],1);b=min(R,key=lambda r:r[1].fun)[1];o=[min((r[1].fun for r in R if r[0]==s)) for s in(0,1)]
            c1,c2,z,r,rt,u,d=lnl(G,L,b.x,full=True,jt=jt);B=np.array(p.map(red,[(n,b.x,jt,k) for k in range(54)],1));s=1.48*np.median(abs(B-np.median(B,0)),0);q=b.x.copy();a0=minimize(lambda h:G.lnl(None,abs(h[0])+1e-4),[.05],method='Nelder-Mead').fun
            np.save(f'phys_{n}.npy',np.r_[[np.r_[b.x,z[2]]],B]);print('%s P %.1f+-%.1f e %.2f+-%.2f Tp %.0f+-%.0f w %.0f+-%.0f i %.0f+-%.0f node %.0f+-%.0f a %.3f+-%.3f au, parallax %.3f+-%.3f, extra scatter %.3f | positions gain %.0f, times chi2 %.1f for %d | the other node: %+.1f'%(n,q[0],s[0],q[1],s[1],q[2],s[2],np.degrees(q[3])%360,np.degrees(s[3]),np.degrees(q[4]),np.degrees(s[4]),np.degrees(q[5])%360,np.degrees(s[5]),q[6],s[6],z[2],s[8],q[7],a0-c1,c2,len(L),max(o)-min(o)),flush=True);print('    leftovers min',np.round(rt,2),'delays',np.round(d,1),flush=True)
