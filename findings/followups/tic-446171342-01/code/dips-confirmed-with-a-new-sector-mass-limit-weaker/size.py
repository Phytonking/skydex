"""Length, ingress and size from the noise-weighted fit of all dips together (transit model with limb darkening), and the star density they ask for"""
import pickle,numpy as np,dips as D
from scipy.optimize import least_squares
from cfg import S as CF,N
R=[r for r in pickle.load(open(f'd/scan_{N}.pkl','rb')) if r[1]=='small']; RR=np.linspace(0,1,26)**.6; MID=(RR[1:]+RR[:-1])/2; mu=np.sqrt(1-MID**2)
def ov(d,a,b):
    d,a=np.broadcast_arrays(d,a); o=np.zeros(d.shape); lo=np.minimum(a,b); i=d<=np.abs(a-b); o[i]=np.pi*lo[i]**2; k=(d<a+b)&~i; x,A=d[k],a[k]; p=np.arccos(np.clip((x*x+A*A-b*b)/(2*x*A),-1,1)); q=np.arccos(np.clip((x*x+b*b-A*A)/(2*x*b),-1,1)); o[k]=A*A*p+b*b*q-.5*np.sqrt(np.maximum((-x+A+b)*(x+A-b)*(x-A+b)*(x+A+b),0)); return o
def hid(d,k,u1=.33,u2=.25):
    o=np.zeros(len(d)); m=d<1+k
    if m.any(): I=1-u1*(1-mu)-u2*(1-mu)**2; c=np.c_[np.zeros(m.sum()),ov(d[m][:,None],RR[None,1:],k)]; o[m]=(np.diff(c,axis=1)*I).sum(1)/(np.pi*I*np.diff(RR**2)).sum()
    return o
def tr(x,k,b,L): v=np.sqrt((1+k)**2-b*b)/(L/48); return 1e6*np.mean([hid(np.hypot(v*(x+d),b),k) for d in np.array([-.4,-.2,0,.2,.4])*D.BIN],0)
DD=[]
for s,_,cs,a,g,e,p,t,y in R:
    c=D.T0+D.P*np.arange(-10,300); c=[x for x in c if t[0]<x<t[-1] and np.isfinite(g[np.argmin(np.abs(cs-x))])]; DD.append((t,y*CF['FIX'],np.linalg.inv(D.cov(t,p)+4e6)/CF['FIX']**2,c))   # FIX: light of other stars in the small circle, from scene.py
FAST=[]
for t,y,K,c in DD:   # only points near a dip matter; the rest of the sum does not change with the dip
    d=np.array([t-x for x in c]); j=abs(d).argmin(0); near=d[j,np.arange(len(t))]; i=np.where(abs(near)<.14)[0]; FAST.append((near[i],(K@y)[i],K[np.ix_(i,i)]))
GX=np.linspace(-.16,.16,321)
def ll(k,b,L,dt=0):
    G=tr(GX,k,b,L); o=0
    for x,Ky,K in FAST: m=np.interp(x-dt,GX,G); o-=m@Ky+.5*m@K@m
    return o
if __name__=='__main__':
    r=np.random.default_rng(1); X=np.array([.03,.3,6.]); W=16; P=np.c_[r.normal(.12,.004,W),r.uniform(0,.6,W),r.normal(CF['dur']*24,.2,W),r.normal(0,.01,W)]
    lp=lambda q:ll(*q) if 0<q[0]<.3 and 0<=q[1]<1.1 and 1.5<q[2]<4.5 and abs(q[3])<.1 else -np.inf
    V=np.array([lp(q) for q in P]); O=[]
    for it in range(900):
        for h in (0,1):
            B=np.arange(W)[1-h::2]
            for j in np.arange(W)[h::2]:
                if r.random()<.5: z=((r.random()+1)**2)/2; c=P[r.choice(B)]; q=c+z*(P[j]-c); f=3*np.log(z)
                else: c,d=P[r.choice(B,2,replace=False)]; q=P[j]+(c-d)*.8; f=0
                v=lp(q)
                if np.log(r.random())<v-V[j]+f: P[j],V[j]=q,v
        if it>250: O.append(P.copy())
    O=np.array(O); h=len(O)//2; print('two halves of the chain differ by (sigma)',np.round((O[:h].mean((0,1))-O[h:].mean((0,1)))/O.std((0,1)),2)); Z=O.reshape(-1,4); q=lambda x,f='%.2f':(f+' (%s to %s)'%(f,f))%tuple(np.percentile(x,[50,16,84])); k,b,L,dt=Z.T; v=np.sqrt((1+k)**2-b*b)/(L/48); rho=(v*D.P/2/np.pi)**3*3*np.pi/(6.674e-11*(D.P*86400)**2)/(1.98847e30/(4/3*np.pi*6.957e8**3))
    Rs=r.normal(CF['R'],.05,len(k)); e=np.minimum(v,1e9); print('share of the fits with a star density below 1.3: %.2f, track above 0.6: %.3f'%(np.mean(rho<1.3),np.mean(b>.6))); print('better than no dip by lnL %.1f'%V.max(),'| ratio',q(k,'%.4f'),'width (Earths, the star)',q(k*Rs*109.08),'track',q(b),'length h',q(L),'clock off by h',q(dt*24),'| star density if the orbit is round',q(rho),'; star itself %.2f'%(CF['M']/CF['R']**3)); m=np.median(Z,0); print('depth in the middle %.0f ppm'%tr(np.array([0.]),*m[:3])[0])
    # folded light: smooth star curve taken off with the noise model, dip kept
    import csv; X=[];Y=[]
    for t,y,K,c in DD:
        mod=sum(tr(t-x-m[3],*m[:3]) for x in c); p=[r_ for r_ in R if len(r_[7])==len(t)][0][6]; pr=p.copy(); pr[2]=-20; S_=D.cov(t,pr)+4e6; y0=y+mod; smooth=S_@K*CF['FIX']**2@y0; res=y-smooth
        for x in c: w=np.abs(t-x-m[3])<.5; X+=list((t[w]-x)*24); Y+=list(res[w])
    X,Y=np.array(X),np.array(Y); w=csv.writer(open(f'p_fold_{N}.csv','w'),lineterminator='\n'); w.writerow(['hours','ppm']); [w.writerow(['%.2f'%X[(X>=a)&(X<a+1)].mean(),'%.0f'%Y[(X>=a)&(X<a+1)].mean()]) for a in np.arange(-12,12,1)]; g=np.linspace(-12,12,121); import datetime as dt_; from clock import corr; n=np.ceil((4408.6-D.T0)/D.P); print('next dips on Earth, UTC:',[(dt_.datetime(2014,12,8,12)+dt_.timedelta(days=float(u-corr(u+2457000,CF['ra'],CF['de'])-69.2/86400))).strftime('%d %b %H:%M') for u in D.T0+m[3]+D.P*np.arange(n,n+3)]); w=csv.writer(open(f'p_fit_{N}.csv','w'),lineterminator='\n'); w.writerow(['hours','ppm']); [w.writerow(['%.2f'%a,'%.0f'%-v]) for a,v in zip(g,tr(g/24-m[3],*m[:3]))]
