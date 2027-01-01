"""Orbit fitted straight to the light curve: every pulsation has one fixed frequency, size and phase; the star's distance changes along the orbit.
Errors from redrawing whole sectors.  Controls: made-up light curves with known orbits and the real leftover noise of other sectors."""
import sys,numpy as np
from multiprocessing import Pool
from orbit import kepler
D=np.load('lc.npy')
def half(D):          # join neighbours into 20-minute points
    o=[]
    for q in np.unique(D[:,2]):
        d=D[D[:,2]==q];i=np.floor((d[:,0]-d[0,0])/(20/1440)).astype(int);c=np.bincount(i);k=c==2;o.append(np.c_[np.bincount(i,d[:,0])[k]/2,np.bincount(i,d[:,1])[k]/2,np.full(k.sum(),q)])
    return np.vstack(o)
t,y,s=half(D).T;T0=2400.;yr=lambda b:(b-936.875)/365.25
z=np.load('ph.npz');F0=z['F'];S=np.load('sol.npz');JT=S['JT'];n=len(JT);GOOD=np.array([k for k in range(n) if JT[k]<50]);UN=np.array([k for k in range(len(F0)) if k not in GOOD]);SE=np.unique(s)
def tau(q,x):
    P,e,T,w,A=np.exp(q[0]),min(max(q[1],0),.95),q[2],q[3],q[4];E=kepler(2*np.pi*((x-T)/P%1),e);return A*((np.cos(E)-e)*np.sin(w)+np.sqrt(1-e*e)*np.sin(E)*np.cos(w))
H=[1e-5,1e-4,1e-5,1e-4,.01];x=yr(t);IX=[np.where(s==q)[0] for q in SE]
def clean(y):
    """unsteady pulsations taken out with free size and phase in each sector, together with the steady ones"""
    o=y.copy()
    for j in IX:
        p=2*np.pi*np.outer(t[j]-T0,np.r_[F0[UN],F0[GOOD]]);A=np.hstack([np.cos(p),np.sin(p)]);c=np.linalg.lstsq(A,y[j],rcond=None)[0];N=len(F0);u=len(UN);k=np.r_[:u,N:N+u];o[j]-=A[:,k]@c[k]
    return o
def normal(y,f,q,ab):
    """normal equations for each sector"""
    ta=tau(q,x);p=2*np.pi*(t-T0-ta/86400)[:,None]*f;C,Sn=np.cos(p),np.sin(p);N=len(f);a,b=ab[:N],ab[N:];g=-a*Sn+b*C;r=y-(C@a+Sn@b);df=g*2*np.pi*(t-T0)[:,None]*1e-6;dt=-(g@(2*np.pi*f))/86400
    O=np.array([(tau(q+h*np.eye(5)[i],x)-tau(q-h*np.eye(5)[i],x))/(2*h) for i,h in enumerate(H)]).T*dt[:,None];J=np.hstack([C,Sn,df,O]);return [(J[j].T@J[j],J[j].T@r[j],r[j]@r[j]) for j in IX],r
def solve(y,q,wt=None,it=12,f=None,ab=None,fixP=False):
    N=len(GOOD);f=F0[GOOD].copy() if f is None else f.copy();q=q.copy();wt=np.ones(len(SE)) if wt is None else wt
    if ab is None:
        p=2*np.pi*(t-T0-tau(q,x)/86400)[:,None]*f;A=np.hstack([np.cos(p),np.sin(p)]);ab=np.linalg.lstsq(A,y,rcond=None)[0]
    lam=1e-3;M,r=normal(y,f,q,ab);c=sum(w*m[2] for w,m in zip(wt,M))
    for _ in range(it):
        A=sum(w*m[0] for w,m in zip(wt,M));g=sum(w*m[1] for w,m in zip(wt,M))
        for _ in range(6):
            B=A+lam*np.diag(np.diag(A))
            if fixP:B[3*N]=0;B[:,3*N]=0;B[3*N,3*N]=1;g[3*N]=0
            st=np.linalg.solve(B,g);q2=q+st[3*N:];q2[1]=np.clip(q2[1],.01,.93);M2,r2=normal(y,f+st[2*N:3*N]*1e-6,q2,ab+st[:2*N]);c2=sum(w*m[2] for w,m in zip(wt,M2))
            if c2<=c:break
            lam*=10
        else:break
        d=c-c2;f=f+st[2*N:3*N]*1e-6;q=q2;ab=ab+st[:2*N];M,r,c=M2,r2,c2;lam=max(lam/10,1e-9)
        if d<c*1e-9:break
    return c,q,f,ab,r
def rep(q):return 'P %.2f e %.3f w %.1f T %.3f A %.1f'%(np.exp(q[0])*365.25,q[1],np.degrees(q[3])%360,q[2]%np.exp(q[0]),q[4])
def bj(seed):
    rng=np.random.default_rng(seed);w=np.bincount(rng.integers(0,len(SE),len(SE)),minlength=len(SE)).astype(float);return solve(Y,Q,w,8,FF,AB)[1]
def pl(a):
    e,seed=a;rng=np.random.default_rng(seed);q=Q.copy();q[1]=e;ta=tau(q,x);p=2*np.pi*(t-T0-ta/86400)[:,None]*FF;N=len(FF);m=np.cos(p)@AB[:N]+np.sin(p)@AB[N:]
    o=np.empty(len(t));ord_=rng.permutation(len(SE))
    for j,k in zip(IX,ord_):o[j]=np.resize(R[IX[k]],len(j))*rng.choice([-1,1])
    b=min((solve(m+o,np.r_[q[0],e0,q[2],q[3],q[4]],None,15) for e0 in(.3,.6)),key=lambda r:r[0]);return np.r_[e,b[1]]
def chunk(a):return solve(Y,Q if len(a)<2 else a[1],a[0],15,FF,AB)
def norm(q):
    q=q.copy()
    if q[4]<0:q[4]*=-1;q[3]+=np.pi
    return q
def st(a):return solve(Y,np.array([np.log(399.6/365.25),.45,a[1],a[0],95.]),None,25)
def boot1(seed):
    rng=np.random.default_rng(seed);early=np.where(SE<50)[0];w=np.bincount(rng.choice(early,len(early)),minlength=len(SE)).astype(float);return solve(Y,Q,w,8,FF,AB)[1]
Y=clean(y)
if __name__=='__main__':
    if sys.argv[1]=='fit':
        print('points',len(t),'steady pulsations',np.round(F0[GOOD],3),'unsteady',np.round(F0[UN],3))
        with Pool(8) as p:R0=p.map(st,[(w,T) for w in(0,1.5,3,4.5) for T in(.3,.95)],chunksize=1)
        for r in R0:print('start ->',rep(norm(r[1])),'%.6e'%r[0])
        c,Q,FF,AB,R=min(R0,key=lambda r:r[0]);q=norm(Q);print('best',rep(q),'leftover %.0f ppm'%(1e6*R.std()));print('chi2 gain over no orbit %.0f'%((solve(Y,np.r_[q[:4],0.],None,0)[0]-c)/R.std()**2));np.savez('direct.npz',Q=q,F=FF,AB=AB,R=R)
    else:
        z=np.load('direct.npz');Q,FF,AB,R=[z[k] for k in('Q','F','AB','R')]
        with Pool(4) as p:
            if sys.argv[1] in('boot','early'):
                B=np.array(p.map(bj if sys.argv[1]=='boot' else boot1,range(80),chunksize=2));B=np.array([norm(b) for b in B]);B[:,0]=np.exp(B[:,0])*365.25;B[:,3]=(np.degrees(B[:,3])+180)%360-180;np.save(sys.argv[1]+'.npy',B)
                for n_,v in zip(('P','e','w','A'),B.T[[0,1,3,4]]):print(sys.argv[1],n_,np.round(np.percentile(v,[2.5,16,50,84,97.5]),3))
            else:
                L={'S1-39':SE<50,'S61-97':SE>50,'odd sectors':np.arange(len(SE))%2==0,'even sectors':np.arange(len(SE))%2==1}
                for n_,r in zip(L,p.map(chunk,[(v.astype(float),) for v in L.values()])):print(n_,rep(norm(r[1])))
                V=np.array(p.map(pl,[(e,k) for e in(.2,.42,.55) for k in range(10)],chunksize=1))
                for e in(.2,.42,.55):v=V[V[:,0]==e];print('planted e',e,'found %.3f +- %.3f'%(v[:,2].mean(),v[:,2].std()),'size %.1f +- %.1f s (true %.1f)'%(abs(v[:,5]).mean(),abs(v[:,5]).std(),Q[4]))
