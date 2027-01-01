"""Joint fit of the dips of TIC 250367029: one clock, one shape, own trend for each dip; light share per sector. fit.py aperture sectors halfwidth degree [star density prior: value error]"""
import csv,sys,numpy as np
from multiprocessing import Pool
sys.path.insert(0,'.')
G=6.674e-11; SUN=1.98847e30/(4/3*np.pi*6.957e8**3); P0,T0=27.26823,3091.015; N={11:-54,38:-27,65:0,102:38,103:39}; EX={11:1800,38:600,65:600,102:600,103:600}; RR=np.linspace(0,1,26)**.6; MID=(RR[1:]+RR[:-1])/2; ECC=float(np.load('d/orb.npy')[7])
SH={int(r['sector']):{k:float(v) for k,v in r.items() if k!='sector'} for r in csv.DictReader(open('share.csv'))}
def ov(d,a,b):
    d,a=np.broadcast_arrays(d,a); o=np.zeros(d.shape); lo=np.minimum(a,b); i=d<=np.abs(a-b); o[i]=np.pi*lo[i]**2; k=(d<a+b)&~i; x,A=d[k],a[k]; p=np.arccos(np.clip((x*x+A*A-b*b)/(2*x*A),-1,1)); q=np.arccos(np.clip((x*x+b*b-A*A)/(2*x*b),-1,1)); o[k]=A*A*p+b*b*q-.5*np.sqrt(np.maximum((-x+A+b)*(x+A-b)*(x-A+b)*(x+A+b),0)); return o
def hid(d,k,u1,u2):
    o=np.zeros(len(d)); m=d<1+k
    if m.any(): mu=np.sqrt(1-MID**2); I=1-u1*(1-mu)-u2*(1-mu)**2; c=np.c_[np.zeros(m.sum()),ov(d[m][:,None],RR[None,1:],k)]; o[m]=(np.diff(c,axis=1)*I).sum(1)/(np.pi*I*np.diff(RR**2)).sum()
    return o
def dip(x,k,b,D,u1,u2,ex):
    v=np.sqrt((1+k)**2-b*b)/(D/2); n=5 if ex>1000 else 3; return sum(hid(np.hypot(v*(x+((i+.5)/n-.5)*ex/86400),b),k,u1,u2) for i in range(n))/n
def dens(k,b,D): v=np.sqrt((1+k)**2-b*b)/(D/2); return (v*P0/2/np.pi)**3*4*np.pi**2/(G*(P0*86400)**2)/(4/3*np.pi*SUN)/ECC   # true density of the star, orbit shape taken from the speeds
def data(ap='mid',sec=(11,38,65,102,103),half=.7,deg=2):
    o={}
    for s in sec:
        z=np.load(f'd/lc_{s}.npz'); x=z['t']-T0-N[s]*P0; k=(np.abs(x)<half)&(z['q']==0)&z['use']; x,y=x[k],z[ap][k]; y=1+(y/np.median(y)-1)/SH[s][ap]; ex=EX[s]
        if s in (65,102,103): j=np.floor(x*144).astype(int); u,i=np.unique(j,return_inverse=True); c=np.bincount(i); x=np.bincount(i,x)/c; y=np.bincount(i,y)/c; x,y=x[c>=2],y[c>=2]
        dg=1 if s==102 else deg; X=np.vander(x/half,dg+1); g=np.abs(x)>.23; r=y-X@np.linalg.lstsq(X[g],y[g],rcond=None)[0]; sd=1.4826*np.median(np.abs(r[g]-np.median(r[g]))); q=~g|(np.abs(r)<4*sd); h=np.floor(x[g]*12); hm=np.array([r[g][h==j].mean() for j in np.unique(h) if (h==j).sum()>2]); beta=max(1,hm.std(ddof=min(2,len(hm)-1))/(sd/np.sqrt(7200/ex))); o[s]=(x[q],y[q],X[q],sd*beta,ex,beta,sd)
    return o
def lnp(p,D,rho=None,full=False):
    """p = clock (min), period (min per 39 cycles), k, b, length (h), u1, u2, or one free time per dip in front"""
    nt=len(p)-5; k,b,L,u1,u2=p[nt:]
    if not(0<=b<1+k and .02<k<.2 and 4<L<16 and 0<=u1 and 0<=u2 and u1+u2<1): return -np.inf
    c=0;O=[]
    for i,s in enumerate(D):
        x,y,X,sd,ex,_,_=D[s]; t=p[0]+p[1]*N[s]/39 if nt==2 else p[i]; m=1-dip(x-t/1440,k,b,L/24,u1,u2,ex); A=X*m[:,None]; z=np.linalg.lstsq(A,y,rcond=None)[0]; r=(y-A@z)/sd; c+=r@r
        if full: O.append((s,x-t/1440,y/(X@z),r))
    l=-.5*c-.5*((u1-.29)/.1)**2-.5*((u2-.27)/.1)**2
    if rho: l-=.5*((dens(k,b,L/24)-rho[0])/rho[1])**2
    return (l,O) if full else l
def chain(a):
    seed,D,NN,nt,rho=a; r=np.random.default_rng(seed); W=24; dim=nt+5; X=[];L=[]
    while len(X)<W:
        p=np.r_[r.normal(0,5,nt),r.normal(.056,.002),r.uniform(0,.6),r.normal(9,.3),r.normal(.29,.05),r.normal(.27,.05)]; l=lnp(p,D,rho)
        if np.isfinite(l): X.append(p);L.append(l)
    X,L=np.array(X),np.array(L);o=[]
    for i in range(NN):
        for h in (0,1):
            B=np.arange(W)[1-h::2]
            for j in np.arange(W)[h::2]:
                if r.random()<.5: z=((r.random()+1)**2)/2; c=X[r.choice(B)]; q=c+z*(X[j]-c); f=(dim-1)*np.log(z)
                else: c,d=X[r.choice(B,2,replace=False)]; q=X[j]+(c-d)*.6+r.normal(0,1e-4,dim); f=0
                l=lnp(q,D,rho)
                if np.log(r.random())<l-L[j]+f: X[j],L[j]=q,l
        o.append(X.copy())
    return np.array(o[NN//3:]).reshape(-1,dim)
q_=lambda x,f='%.4f':(f+' (%s to %s)'%(f,f))%tuple(np.percentile(x,[50,16,84]))
def job(a): n,ap,sec,half,deg,nt,rho,seed,NN=a; D=data(ap,sec,half,deg); return n,chain((seed,D,NN,nt,rho)),{s:(D[s][6]*100,D[s][5]) for s in D}
ALL=(11,38,65,102,103); OLD=(11,38,65,103)
RUNS={'a':[('main','mid',ALL,.7,2,2,None,i,420) for i in range(4)]+[('small','small',ALL,.7,2,2,None,8,420),('large','large',ALL,.7,2,2,None,8,420),('without S102','mid',OLD,.7,2,2,None,8,420),('wide, cubic','mid',ALL,1.,3,2,None,8,420),('free times','mid',ALL,.7,2,5,None,8,420)]}
if __name__=='__main__':
    if sys.argv[1]=='star': rho=(float(sys.argv[2]),float(sys.argv[3])); RUNS['star']=[('star density used','mid',ALL,.7,2,2,rho,i,500) for i in range(4)]
    with Pool(9) as p: O=p.map(job,RUNS[sys.argv[1]],chunksize=1)
    f=O[0][0]; C=[z for n,z,_ in O if n==f]; M=np.array([c.mean(0) for c in C]); V=np.array([c.var(0) for c in C]); print('chains agree to %.2f sigma'%(M.std(0,ddof=1)/np.sqrt(V.mean(0))).max(),'| noise per point, %:',' '.join('S%d %.3f (x%.2f)'%(s,*v) for s,v in O[0][2].items())); Z=np.concatenate(C); np.save(f'd/post_{sys.argv[1]}.npy',Z)
    for n,z in [(f,Z)]+[(n,z) for n,z,_ in O[len(C):]]:
        nt=z.shape[1]-5; k,b,L=z[:,nt],z[:,nt+1],z[:,nt+2]; print('%-17s'%n,('T(S65) %.4f +- %.4f P %.5f +- %.5f'%(T0+z[:,0].mean()/1440,z[:,0].std()/1440,P0+z[:,1].mean()/39/1440,z[:,1].std()/39/1440) if nt==2 else ' '.join('S%d %.4f+-%.4f (%.1f min)'%(s,T0+N[s]*P0+z[:,i].mean()/1440,z[:,i].std()/1440,z[:,i].mean()) for i,s in enumerate(ALL))),'| ratio',q_(k),'track',q_(b,'%.2f'),'length',q_(L,'%.2f'),'h; star density',q_(dens(k,b,L/24),'%.3f'))
