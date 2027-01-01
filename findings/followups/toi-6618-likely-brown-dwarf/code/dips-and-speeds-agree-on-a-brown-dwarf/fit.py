"""Both stars: joint fit of all dips. Each dip has its own straight or curved trend, solved exactly; planet size, track, star density, period and time are free."""
import sys,numpy as np
from cfg import C as Q,S as NS
from multiprocessing import Pool
P0,T00=Q['P'],Q['T0']; G=6.674e-11; SUN=1.98847e30/(4/3*np.pi*6.957e8**3); EXP=Q['EXP']
RR=np.linspace(0,1,21)**.6; MID=(RR[1:]+RR[:-1])/2
def ov(d,a,b):
    o=np.zeros(np.broadcast(d,a).shape); d,a=np.broadcast_arrays(d,a); lo=np.minimum(a,b); i=d<=np.abs(a-b); o[i]=np.pi*lo[i]**2; k=(d<a+b)&~i; x,A=d[k],a[k]
    p=np.arccos(np.clip((x*x+A*A-b*b)/(2*x*A),-1,1)); q=np.arccos(np.clip((x*x+b*b-A*A)/(2*x*b),-1,1)); o[k]=A*A*p+b*b*q-.5*np.sqrt(np.maximum((-x+A+b)*(x+A-b)*(x-A+b)*(x+A+b),0)); return o
def hidden(d,k,u1,u2):
    o=np.zeros(len(d)); m=d<1+k
    if not m.any(): return o
    mu=np.sqrt(1-MID**2); I=1-u1*(1-mu)-u2*(1-mu)**2; c=ov(d[m][:,None],RR[None,1:],k); c=np.c_[np.zeros(m.sum()),c]; o[m]=(np.diff(c,axis=1)*I).sum(1)/(np.pi*I*np.diff(RR**2)).sum(); return o
def aR(rho,P): return (G*rho*SUN*4/3*np.pi*(P*86400)**2/(4*np.pi**2))**(1/3)
def dip(dt,k,b,rho,u1,u2,ex,P=P0,n=5):
    a=aR(rho,P); off=((np.arange(n)+.5)/n-.5)*ex/86400 if ex>300 else np.array([0.]); o=0
    for z in off: x=2*np.pi*(dt+z)/P; d=np.sqrt((a*np.sin(x))**2+(b*np.cos(x))**2); o=o+hidden(np.where(np.cos(x)>0,d,9),k,u1,u2)
    return o/len(off)
import csv
SH={int(r['sector']):{k:float(v) for k,v in r.items() if k!='sector'} for r in csv.DictReader(open(f'share{NS}.csv'))}   # part of the light that is the star's
L_AP=('small','large','huge')
COR=True   # take off the other stars' light
FLUX=4500.
def segs(ap='small',half=Q['half'],deg=2,D=None,P=P0,skip=()):
    D=np.load(f'd/lc{NS}.npz') if D is None else D; o=[]
    for s in [s for s in EXP if f'{s}_t' in D]:
        if s not in SH: continue
        t,y=D[f'{s}_t'],D[f'{s}_{ap}']; n=np.round((t-T00)/P).astype(int)
        for i in np.unique(n):
            x=t-T00-i*P; k=(n==i)&(np.abs(x)<half)
            if s in skip or (k&(np.abs(x)<.18)).sum()<.25/EXP[s]*86400 or min((k&(x<-Q['mask']-.01)).sum(),(k&(x>Q['mask']+.01)).sum())<5: continue
            if np.ptp(D[f'{s}_bg'][k])*8>.3*FLUX: continue   # rule set before any fit: the sky under the aperture must stay within 30% of the star
            tt,yy=t[k],y[k]/np.median(y[k]); q_=SH[s][ap] if COR else 1.; yy=1+(yy-1)/q_
            
            for _ in range(2): X=np.vander((tt-T00-i*P)/half,deg+1); g=np.abs(tt-T00-i*P)>Q['mask']; r=yy-X@np.linalg.lstsq(X[g],yy[g],rcond=None)[0]; sd=1.4826*np.median(np.abs(r[g]-np.median(r[g]))); q=(r<4*sd)&((r>-4*sd)|~g); tt,yy=tt[q],yy[q]
            if EXP[s]==200:
                j=np.unique(np.floor(tt*72),return_inverse=True)[1]; c=np.bincount(j); tt=np.bincount(j,tt)/c; yy=np.bincount(j,yy)/c; u=c==6; tt,yy=tt[u],yy[u]; sd=sd/np.sqrt(6)
            X=np.vander((tt-T00-i*P)/half,deg+1); o.append(dict(s=s,n=i,t=tt,y=yy,X=X,sd=sd))
    return o
def fast(S,T,P,k,b,rho,u1,u2):
    """same as chi, with one call of the planet model for all dips"""
    X=[g['t']-T-g['n']*P for g in S]; L=np.cumsum([0]+[len(x) for x in X]); X=np.concatenate(X); M=np.ones(len(X)); E=np.concatenate([np.full(len(g['t']),max(1200 if EXP[g['s']]==200 else 600,EXP[g['s']])) for g in S]); w=np.abs(X)<Q['mask']+.04
    for ex in (600,1200,1800): q=w&(E==ex); M[q]-=dip(X[q],k,b,rho,u1,u2,ex,n=3 if ex<1800 else 5)
    c=0
    for i,g in enumerate(S): m=M[L[i]:L[i+1]]; A=g['X']*m[:,None]; r=g['y']-A@np.linalg.solve(A.T@A,A.T@g['y']); c+=(r@r)/g['sd']**2
    return c
def chi(S,T,P,k,b,rho,u1,u2,full=False):
    c=0; R=[]
    for g in S:
        x=g['t']-T-g['n']*P; w=np.abs(x)<Q['mask']+.04; m=np.ones(len(x)); m[w]-=dip(x[w],k,b,rho,u1,u2,max(1200 if EXP[g['s']]==200 else 600,EXP[g['s']])); A=g['X']*m[:,None]; z=np.linalg.lstsq(A,g['y'],rcond=None)[0]; r=(g['y']-A@z)/g['sd']; c+=r@r
        if full: R.append((g,r,z,m))
    return (c,R) if full else c
U=Q['U']   # TESS light, with a wide allowance
PRI=None
def lp(p,S,scale=1.):
    dT,dP,k,b,lr,u1,u2=p
    if not(0<=b<1+k and .01<k<.2 and -3<lr<2 and 0<=u1 and 0<=u2 and u1+u2<1): return -np.inf
    return -.5*fast(S,T00+dT,P0+dP,k,b,np.exp(lr),u1,u2)/scale-.5*((u1-U[0])/.1)**2-.5*((u2-U[1])/.1)**2-(0 if PRI is None else .5*((np.exp(lr)-PRI[0])/PRI[1])**2)
ST=np.array([.001,2e-5,.0006,.15,.15,.07,.07])
def chain(a):
    seed,S,scale,N=a; r=np.random.default_rng(seed); W=18; X=[]; L=[]
    while len(X)<W:
        p=np.r_[r.normal(0,.001),r.normal(0,1e-5),r.normal(Q['k'],.0015),r.uniform(0,.7),r.normal(Q['lr'],.2),r.normal(U[0],.05),r.normal(U[1],.05)]; l=lp(p,S,scale)
        if np.isfinite(l): X.append(p); L.append(l)
    X,L=np.array(X),np.array(L); o=[]
    for i in range(N):
        for h in (0,1):
            A=np.arange(W)[h::2]; B=np.arange(W)[1-h::2]
            for j in A:
                if r.random()<.5: z=((r.random()+1)**2)/2; c=X[r.choice(B)]; q=c+z*(X[j]-c); f=(len(q)-1)*np.log(z)
                else: c,d=X[r.choice(B,2,replace=False)]; q=X[j]+(c-d)*.6+r.normal(0,1e-3,7)*ST; f=0
                l=lp(q,S,scale)
                if np.log(r.random())<l-L[j]+f: X[j],L[j]=q,l
        o.append(np.c_[X,L].copy())
    return np.array(o)
def q3(x): a=np.percentile(x,[16,50,84]); return '%.5g (+%.2g -%.2g)'%(a[1],a[2]-a[1],a[1]-a[0])
def duration(k,b,rho,P=P0): a=aR(rho,P); return P/np.pi*24*np.arcsin(np.sqrt(np.maximum((1+k)**2-b*b,0))/np.sqrt(a*a-b*b))
if __name__=='__main__':
    ap=sys.argv[1]; deg=int(sys.argv[2]); N=int(sys.argv[3]); PRI=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>4 else None; S=segs(ap,deg=deg); skip=[]
    from scipy.optimize import minimize
    f=minimize(lambda p:-lp(p*ST,S) if np.isfinite(lp(p*ST,S)) else 1e9,np.array([0,0,Q['k'],.3,Q['lr'],*U])/ST,method='Nelder-Mead',options=dict(maxiter=900,xatol=.02,fatol=.05)); p=f.x*ST; c,R=chi(S,T00+p[0],P0+p[1],p[2],p[3],np.exp(p[4]),p[5],p[6],True); n=sum(len(g['t']) for g in S)
    be=[]
    for g,r,_,_ in R:
        m=int(round(3600/max(1200 if EXP[g['s']]==200 else 600,EXP[g['s']]))); 
        if m>1: q=r[:len(r)//m*m].reshape(-1,m).mean(1); be.append(q.std()*np.sqrt(m)/r.std())
    beta=max(1,np.median(be)); rc=c/n; sc=rc*beta**2; print(ap,'trend',deg,'star density',PRI,'| dips',len(S),'points',n,'chi2/n %.3f, one-hour noise factor %.2f, errors scaled by %.2f'%(rc,beta,np.sqrt(sc)))
    with Pool(3) as pl: C=pl.map(chain,[(i,S,sc,N) for i in range(3)])
    M=np.array([c[N//3:,:,:7].reshape(-1,7).mean(0) for c in C]); V=np.array([c[N//3:,:,:7].reshape(-1,7).var(0) for c in C]); print('  chains agree to (in sigma)',np.round(M.std(0,ddof=1)/np.sqrt(V.mean(0)),2))
    Z=np.concatenate([c[N//3:].reshape(-1,8) for c in C]); k,b,rho=Z[:,2],Z[:,3],np.exp(Z[:,4]); np.save(f'd/post{NS}_{ap}_{deg}_{"star" if PRI else "free"}.npy',Z)
    print('  T0 BJD 2457000 +',q3(T00+Z[:,0]),' %.5f +- %.5f'%(T00+Z[:,0].mean(),Z[:,0].std()),'P %.6f +- %.6f'%(P0+Z[:,1].mean(),Z[:,1].std())); print('  size ratio',q3(k),'| track',q3(b),'(95%% below %.2f)'%np.percentile(b,95),'| star density',q3(rho),'suns | duration h',q3(duration(k,b,rho)),'| a/R',q3(aR(rho,P0)))
