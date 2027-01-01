"""Joint fit of the three dips (sectors 5, 98, 107): one shape, three free times, own trend for each dip"""
import csv,sys,numpy as np
from multiprocessing import Pool
sys.argv=[sys.argv[0]]+sys.argv[1:]
G=6.674e-11; SUN=1.98847e30/(4/3*np.pi*6.957e8**3); P=141.457; GUESS={5:1445.046,98:3991.268,107:4274.190}; EX={5:1800,98:200,107:200}; RR=np.linspace(0,1,26)**.6; MID=(RR[1:]+RR[:-1])/2
SH={int(r['sector']):{k:float(v) for k,v in r.items() if k!='sector'} for r in csv.DictReader(open('share.csv'))}
def ov(d,a,b):
    d,a=np.broadcast_arrays(d,a); o=np.zeros(d.shape); lo=np.minimum(a,b); i=d<=np.abs(a-b); o[i]=np.pi*lo[i]**2; k=(d<a+b)&~i; x,A=d[k],a[k]; p=np.arccos(np.clip((x*x+A*A-b*b)/(2*x*A),-1,1)); q=np.arccos(np.clip((x*x+b*b-A*A)/(2*x*b),-1,1)); o[k]=A*A*p+b*b*q-.5*np.sqrt(np.maximum((-x+A+b)*(x+A-b)*(x-A+b)*(x+A+b),0)); return o
def hid(d,k,u1,u2):
    o=np.zeros(len(d)); m=d<1+k
    if m.any(): mu=np.sqrt(1-MID**2); I=1-u1*(1-mu)-u2*(1-mu)**2; c=np.c_[np.zeros(m.sum()),ov(d[m][:,None],RR[None,1:],k)]; o[m]=(np.diff(c,axis=1)*I).sum(1)/(np.pi*I*np.diff(RR**2)).sum()
    return o
def dip(x,k,b,D,u1,u2,ex,n=None):
    """D = length from first to last touch (days)"""
    v=np.sqrt((1+k)**2-b*b)/(D/2); n=n or (9 if ex>1000 else 3); return sum(hid(np.hypot(v*(x+((i+.5)/n-.5)*ex/86400),b),k,u1,u2) for i in range(n))/n
def data(ap='mid',half=.35,deg=2,sec=(5,98,107),bad=False):
    o={}
    for s in sec:
        z=np.load(f'd/lc_{s}.npz'); x=z['t']-GUESS[s]; k=(np.abs(x)<half)&((z['q']==0)|bad); x,y=x[k],z[ap][k]; y=1+(y/np.median(y)-1)/SH[s][ap]; ex=EX[s]
        if ex==200: j=np.floor(x*144).astype(int); u,i=np.unique(j,return_inverse=True); c=np.bincount(i); x=np.bincount(i,x)/c; y=np.bincount(i,y)/c; x,y=x[c>=2],y[c>=2]; ex=600
        X=np.vander(x/half,deg+1); g=np.abs(x)>.085; r=y-X@np.linalg.lstsq(X[g],y[g],rcond=None)[0]; sd=1.4826*np.median(np.abs(r[g]-np.median(r[g]))); q=~g|(np.abs(r)<4*sd); h=np.floor(x[g]*24); hm=np.array([r[g][h==j].mean() for j in np.unique(h) if (h==j).sum()>1]); nh=max(1,round(3600/ex)); beta=max(1,hm.std(ddof=2)/(sd/np.sqrt(nh))); o[s]=(x[q],y[q],X[q],sd*beta,ex,beta,sd)
    return o
def lnp(p,D,full=False):
    """p = times (min from guess) of each dip, k, b, length (h), u1, u2"""
    n=len(D); k,b,L,u1,u2=p[n:]
    if not(0<=b<1+k and .05<k<.4 and 1<L<8 and 0<=u1 and 0<=u2 and u1+u2<1): return -np.inf
    c=0; O=[]
    for i,s in enumerate(D):
        x,y,X,sd,ex,_,_=D[s]; m=1-dip(x-p[i]/1440,k,b,L/24,u1,u2,ex); A=X*m[:,None]; z=np.linalg.lstsq(A,y,rcond=None)[0]; r=(y-A@z)/sd; c+=r@r
        if full: O.append((s,x-p[i]/1440,y/(X@z),m,r))
    l=-.5*c-.5*((u1-.38)/.1)**2-.5*((u2-.22)/.1)**2; return (l,O) if full else l
def chain(a):
    seed,D,N=a; r=np.random.default_rng(seed); n=len(D); W=24; dim=n+5; X=[];L=[]
    while len(X)<W:
        p=np.r_[r.normal(0,4,n),r.normal(.148,.004),r.uniform(0,.5),r.normal(3.4,.1),r.normal(.38,.05),r.normal(.22,.05)]; l=lnp(p,D)
        if np.isfinite(l): X.append(p);L.append(l)
    X,L=np.array(X),np.array(L); o=[]
    for i in range(N):
        for h in (0,1):
            B=np.arange(W)[1-h::2]
            for j in np.arange(W)[h::2]:
                if r.random()<.5: z=((r.random()+1)**2)/2; c=X[r.choice(B)]; q=c+z*(X[j]-c); f=(dim-1)*np.log(z)
                else: c,d=X[r.choice(B,2,replace=False)]; q=X[j]+(c-d)*.6+r.normal(0,1e-3,dim); f=0
                l=lnp(q,D)
                if np.log(r.random())<l-L[j]+f: X[j],L[j]=q,l
        o.append(X.copy())
    return np.array(o[N//3:]).reshape(-1,dim)
def run(D,N=500,seeds=3,pool=None): J=[(i,D,N) for i in range(seeds)]; return (pool.map if pool else map)(chain,J)
if __name__=='__main__':
    with Pool(9) as pl:
        for ap,half,deg in (('mid',.35,2),('small',.35,2),('large',.35,2)):
            D=data(ap,half,deg); C=list(pl.map(chain,[(i,D,450) for i in range(3)])); M=np.array([c.mean(0) for c in C]); V=np.array([c.var(0) for c in C]); Z=np.concatenate(C)
            if ap=='mid': np.save('d/post.npy',Z)
            print(ap,'noise per point (%):',' '.join('S%d %.2f (x%.2f)'%(s,100*D[s][6],D[s][5]) for s in D),'| chains agree to %.2f sigma'%(M.std(0,ddof=1)/np.sqrt(V.mean(0))).max())
            T=[2457000+GUESS[s]+Z[:,i]/1440 for i,s in enumerate(D)]; print('  times:',' '.join('S%d %.5f +- %.5f'%(s,t.mean(),t.std()) for s,t in zip(D,T))); q=lambda x:'%.4f (%.4f to %.4f)'%tuple(np.percentile(x,[50,16,84])); k,b,L=Z[:,3],Z[:,4],Z[:,5]; print('  size ratio',q(k),'track',q(b),'length h',q(L)); v=np.sqrt((1+k)**2-b*b)/(L/48); rho=(v*P/2/np.pi)**3*4*np.pi**2/(G*(P*86400)**2)/(4/3*np.pi*SUN); print('  star density if the orbit were round',q(rho)); late=(T[2]-T[1]-2*(T[1]-T[0])/18)*1440; print('  sector 107 against the clock of the other two: %.1f +- %.1f min late'%(late.mean(),late.std()))
