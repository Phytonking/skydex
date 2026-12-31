"""Checks of the outer orbit: wrong inner periods, redrawn crossings, shuffled MACHO nights, nights near crossings by era, next crossings"""
import numpy as np,data,orb
from scipy.optimize import minimize
from multiprocessing import Pool
best={i:np.load(f'd/orb_turn_{i}.npy')[0,1:] for i in (0,1)}; t0,B0=orb.t.copy(),orb.B.copy()
def refit(q,inn,n=3):
    free=[0,1,2,3,4,5]+([6,7,8] if inn else []); st=np.array([.02,.7,.04,.1,.3,.3,.3,.3,.6]); f=lambda x:orb.like(np.r_[[x[free.index(i)] if i in free else q[i] for i in range(9)]],'turn',inn); x=q[free]
    for _ in range(n): S=np.vstack([x]+[x+st[free]*(np.arange(len(free))==i) for i in range(len(free))]); r=minimize(f,x,method='Nelder-Mead',options=dict(initial_simplex=S,maxiter=1500,xatol=1e-4,fatol=1e-4)); x=r.x
    z=q.copy(); z[free]=x; return r.fun,z
def wrong(PI):
    data.PI,sv=PI,data.PI; o=min((refit(np.r_[best[0][:5],np.log(.4),1.1,1.1,s],1,2) for s in (0,1.05,2.1,3.14,4.2,5.2)),key=lambda r:r[0]); data.PI=sv; return o[0]
def boot(s):
    g=np.random.default_rng(s); i=g.integers(0,len(t0),len(t0)); orb.t,orb.B=t0[i],B0[i]; c,z=refit(best[1]+g.normal(0,1,9)*[.01,.3,.02,.05,.1,.05,.1,.1,.2],1,3); orb.t,orb.B=t0,B0; return z
def when(z,k,B):
    """crossing k of kind B by the clock alone"""
    T=z[1]+z[0]*k
    for _ in range(6):
        w=z[3]+z[4]*(T-9900)/36525; M=orb.ecl(z[2],w,z[0],z[1],None,np.array(B))+w; b=z[1]+z[0]*(M/2/np.pi); T=b+z[0]*np.round((z[1]+z[0]*k-b)/z[0]) if _==0 else b+z[0]*np.round((T-b)/z[0])
    return T
if __name__=='__main__':
    g=np.random.default_rng(5); PP=np.r_[g.uniform(5.6,6.38,60),g.uniform(6.56,7.4,60)]
    with Pool(9) as p: W=np.array(p.map(wrong,PP,chunksize=2)); Z=np.array(p.map(boot,range(200),chunksize=4))
    print('gain from the inner pair: real 2lnL +%.1f; with 120 wrong inner periods median +%.1f, largest +%.1f, as large as the real one: %d'%(2*(orb.like(best[0],'turn',0)-orb.like(best[1],'turn',1)),2*np.median(orb.like(best[0],'turn',0)-W),2*(orb.like(best[0],'turn',0)-W).max(),(W<=orb.like(best[1],'turn',1)).sum()))
    Z[:,8]=(Z[:,8]-best[1][8]+np.pi)%(2*np.pi)-np.pi+best[1][8]
    for j,nm,f in ((0,'period',1),(2,'eccentricity',1),(4,'turn deg/yr',57.296/100),(6,'K1',1),(7,'K2',1),(8,'inner phase deg',57.296)): print('  %-16s %.4g (95%%: %.5g to %.5g)'%(nm,best[1][j]*f,*(np.percentile(Z[:,j],[2.5,97.5])*f)))
    ref=9924.4
    k0=[k for k in range(-90,20)]; print('next crossings (JD-2450000, 95% of the clock; the inner pair adds up to about 1.4 d)')
    from datetime import datetime,timedelta
    dt=lambda T:(datetime(2000,1,1,12)+timedelta(days=T-1545)).strftime('%Y-%m-%d')
    for B in (False,True):
        A=sorted({round(float(when(best[1],k,B)),2) for k in range(-4,16)}); 
        for T in A:
            if 10900<T<11700:
                S=[]
                for z in Z: c=[float(when(z,k,B)) for k in range(int((T-z[1])/z[0])-2,int((T-z[1])/z[0])+3)]; S.append(min(c,key=lambda x:abs(x-T)))
                print('  %s %.1f %s (%.1f to %.1f)'%('B' if B else 'A',T,dt(T),*np.percentile(S,[2.5,97.5])))
    print('nights within 1 day of an expected crossing (turning orbit), and how many were dim; inner eclipses left out')
    D=data.load(); cr={B:sorted({round(float(when(best[1],k,B)),2) for k in range(-90,12)}) for B in (False,True)}
    for nm,lo,hi in (('MACHO',-1200,1700),('OGLE-III',2000,5200),('OGLE-IV',5200,7400),('Gaia',6900,8900),('OGLE-IV',7400,9500),('OGLE-IV',9500,10500)):
        t,y,e=D[nm]; k=(t>lo)&(t<hi)&((data.inner(t)>.05)|(nm=='MACHO')); t,y,e=t[k],y[k],e[k]; o=[]
        for B in (False,True):
            near=np.array([np.abs(np.array(cr[B])-x).min()<1.6 for x in t]); n=np.floor(t+.2); N=np.unique(n[near]); o.append('%s %d of %d'%('B' if B else 'A',sum((y[n==x]>np.maximum(4*e[n==x],.06)).any() for x in N),len(N)))
        far=np.array([min(np.abs(np.array(cr[B])-x).min() for B in cr)>3 for x in t]); n=np.floor(t+.2); N=np.unique(n[far]); print('  %-8s %.0f-%.0f: %s; far from crossings %d of %d'%(nm,1995.8+lo/365.25,1995.8+hi/365.25,', '.join(o),sum((y[n==x]>np.maximum(4*e[n==x],.06)).any() for x in N),len(N)))
    t,y,e=D['MACHO']; n=np.floor(t+.2); N=np.unique(n); dim=np.array([x for x in N if (y[n==x]>np.maximum(4*e[n==x],.06)).any()])
    def share(q): d=(q[:,None]-np.arange(0,143.3,1))%143.3; c=d<6; f=c.sum(0).argmax(); l=~c[:,f]; return c[:,f].sum()+(c&l[:,None]).sum(0).max()
    sh=[share(g.choice(N,len(dim),replace=False)) for _ in range(5000)]; print('MACHO: %d dim nights, %d in the two best 6-day windows of 143.3 d; 5000 random draws of nights: at most %d'%(len(dim),share(dim),max(sh)))
