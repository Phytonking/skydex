"""Spot model (quasi-periodic Gaussian process) + five planets. Planet swings and zero points are linear and integrated out exactly; the 4 spot numbers and one extra error per telescope are sampled."""
import csv,numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
PL={'b':(3.795963,2458773.2964),'c':(6.203449,2458770.90586),'d':(14.175685,2458769.79682),'e':(19.590025,2458782.46935),'f':(29.54115,2458793.2786)}
def nightly(t,v,e):
    n=np.floor(t-.2); o=[]
    for u in np.unique(n): k=n==u; w=1/e[k]**2; o.append((np.average(t[k],weights=w),np.average(v[k],weights=w),w.sum()**-.5))
    return np.array(o).T
def load(use='hep',col='v',ecol='e',skip=(),split='e'):
    """split: telescopes with two zero points (ESPRESSO 2020 and 2024; HARPS before and after the 2020 closure)"""
    T=[];V=[];E=[];I=[]
    for i in use:
        if i=='p': d=np.array([[float(x) for x in l.split('\t')[1:4]] for l in open('entry/pfs.tsv') if l.startswith('1233')]); t,v,e=d[:,0]+2450000,d[:,1],d[:,2]
        else:
            R=[r for r in csv.DictReader(open(f'own_{i}.csv')) if r['file'] not in skip and float(r['e'])<3]; t,v,e=(np.array([float(r[k]) for r in R]) for k in('bjd',col,ecol))
        t,v,e=nightly(t,v,e); T.append(t);V.append(v);E.append(e);I+=[('x' if (i=='e' and 'e' in split and a<2459500) else 'g' if (i=='h' and 'h' in split and a<2458990) else i) for a in t]
    T,V,E,I=np.concatenate(T),np.concatenate(V),np.concatenate(E),np.array(I); o=np.argsort(T); return T[o],V[o],E[o],I[o]
def design(t,I,pl='bcdef',eph=PL,split=None,sc=False):
    """columns: planets (speed = -K sin(phase)), then zero points; sc adds the free-phase partner of each planet"""
    X=[]
    for p in pl:
        P,t0=eph[p]; a=2*np.pi*(t-t0)/P; X.append(-np.sin(a)); 
        if sc: X.append(np.cos(a))
    for i in sorted(set(I)): X.append((I==i)*1.)
    return np.array(X).T
M={'x':'e','g':'h'}
def tels(I): return sorted({M.get(i,i) for i in I})
def cov(t,e,I,h):
    la,ll,lp,lg=h[:4]; D=t[:,None]-t[None]; K=np.exp(2*la-D**2/(2*np.exp(2*ll))-np.sin(np.pi*D/np.exp(lp))**2/(2*np.exp(2*lg)))
    J=tels(I); j=np.array([h[4+J.index(M.get(i,i))] for i in I]); K[np.diag_indices(len(t))]+=e**2+np.exp(2*j); return K
def solve(t,v,e,I,h,X):
    L=cho_factor(cov(t,e,I,h),lower=True); CX=cho_solve(L,X); A=X.T@CX; B=np.linalg.inv(A); m=B@(CX.T@v); r=v-X@m
    return -.5*(r@cho_solve(L,r))-np.log(np.diag(L[0])).sum()-.5*np.linalg.slogdet(A)[1],m,B
def prior(h):
    if not(np.log(.1)<h[0]<np.log(20) and np.log(5)<h[1]<np.log(300) and np.log(8)<h[2]<np.log(60) and np.log(.1)<h[3]<np.log(3) and all(np.log(.05)<x<np.log(10) for x in h[4:])): return -np.inf
    return 0.
def post(h,*a):
    p=prior(h)
    if not np.isfinite(p): return -1e10
    try: return p+solve(a[0],a[1],a[2],a[3],h,a[4])[0]
    except np.linalg.LinAlgError: return -1e10
def best(t,v,e,I,X,starts=(12,18,25,35)):
    B=None; n=len(tels(I))
    for P in starts:
        h0=np.r_[np.log(2.5),np.log(30),np.log(P),np.log(.5),[0.]*n]; s=np.vstack([h0]+[h0+.3*np.eye(len(h0))[k] for k in range(len(h0))])
        r=minimize(lambda h:-post(h,t,v,e,I,X),h0,method='Nelder-Mead',options=dict(initial_simplex=s,maxiter=900,xatol=.01,fatol=.02))
        if B is None or -r.fun>B[0]: B=(-r.fun,r.x)
    return B
def sample(t,v,e,I,X,h0,n=500,nw=40,seed=1):
    """stretch-move sampler; returns spot numbers and planet swings (drawn from their exact linear spread)"""
    g=np.random.default_rng(seed); W=h0+.05*g.normal(size=(nw,len(h0))); W=np.array([w if prior(w)==0 else h0 for w in W]); lp=np.array([post(w,t,v,e,I,X) for w in W]); H=[];K=[]
    for it in range(n):
        for s in(0,1):
            a=np.arange(s,nw,2); b=np.arange(1-s,nw,2)
            for k in a:
                z=(1+g.random())**2/2; q=W[g.choice(b)]; y=q+z*(W[k]-q); l=post(y,t,v,e,I,X)
                if np.log(g.random())<(len(h0)-1)*np.log(z)+l-lp[k]: W[k]=y; lp[k]=l
        if it>=n//3 and it%4==0:
            for w in W[::2]: _,m,B=solve(t,v,e,I,w,X); H.append(w.copy()); K.append(g.multivariate_normal(m,B))
    return np.array(H),np.array(K)
