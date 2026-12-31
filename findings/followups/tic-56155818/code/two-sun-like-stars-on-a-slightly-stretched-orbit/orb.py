"""Two stars with darker edges on a stretched orbit, fitted to TESS (own light curves) and Gaia G together. Tests: round orbit, no lopsided part, turning axis, half the period; ranges from redrawn eclipses."""
import csv,numpy as np,lc as L
from scipy.optimize import least_squares
from multiprocessing import Pool
S='5643118806793783552'; g=np.array([(float(r['g_obs_time'])-1802.5,float(r['g_flux']),float(r['g_flux_error'])) for r in csv.DictReader(open(f'd/EP_{S}.csv')) if r['g_flux'] not in('','null','NaN')]).T
g=g[:,np.isfinite(g[1])]; gm=np.median(g[1]); g[1:]/=gm; gs=max(L.mad(g[1]),np.median(g[2]))
z=np.load('d/lc.npz'); t0,y0,e0,s0=z['t'],z['y'],z['e'],z['s']; k=L.window(t0,.45); T,Y,E,SEC=t0[k],y0[k],e0[k],s0[k]
US,IS=np.unique(SEC,return_inverse=True); TM=2900.
NM=['tA','P','r1','r2','J','cosi','ecosw','esinw','wdot','F0']; u=.5
def overlap(d,a,b):
    d=np.maximum(d,1e-9); lo=min(a,b); o=np.where(d<=abs(a-b),np.pi*lo**2,0.); k=(d<a+b)&(d>abs(a-b)); D=d[k]; x=np.arccos(np.clip((D*D+a*a-b*b)/(2*D*a),-1,1)); w=np.arccos(np.clip((D*D+b*b-a*a)/(2*D*b),-1,1)); o[k]=a*a*x+b*b*w-.5*np.sqrt(np.maximum((-D+a+b)*(D+a-b)*(D-a+b)*(D+a+b),0)); return o
MU=np.linspace(0,1,13)[1:]
def hidden(d,a,b):
    """light lost from star a (linear edge darkening u) behind star b, as a share of star a"""
    I=1-u*(1-np.sqrt(1-np.r_[0,(MU[:-1]+MU[1:])/2,1][:len(MU)]**2)); o=np.zeros(len(d)); pr=np.zeros(len(d)); tot=0
    rr=np.r_[0,MU]; mid=(rr[1:]+rr[:-1])/2; I=1-u*(1-np.sqrt(1-mid**2))
    for r,i,lo in zip(rr[1:],I,rr[:-1]): c=overlap(d,a*r,b); o+=i*(c-pr); pr=c; tot+=i*np.pi*a*a*(r*r-lo*lo)
    return o/tot
def geom(p,t):
    e=np.hypot(p[6],p[7]); w0=np.arctan2(p[7],p[6]); w=w0+p[8]*(t-TM)/365.25
    # time of the first eclipse (star 2 in front) at t=TM epoch
    n0=np.round((TM-p[0])/p[1]); nu=np.pi/2-w0; Ea=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2)); M0=Ea-e*np.sin(Ea); lam0=M0+w0
    lam=lam0+2*np.pi*(t-(p[0]+n0*p[1]))/p[1]; M=lam-w; A=M+e*np.sin(M)
    for _ in range(5): A=A-(A-e*np.sin(A)-M)/(1-e*np.cos(A))
    v=2*np.arctan2(np.sqrt(1+e)*np.sin(A/2),np.sqrt(1-e)*np.cos(A/2)); s=np.sin(v+w); return (1-e*np.cos(A))*np.sqrt(np.maximum(1-s*s*(1-p[5]**2),0)),s
def model(p,t):
    d,s=geom(p,t); o=np.zeros(len(t)); k=d<p[2]+p[3]; dd,ss=d[k],s[k]; l1=p[2]**2/(p[2]**2+p[4]*p[3]**2); f=np.where(ss>0,l1*hidden(dd,p[2],p[3]),(1-l1)*hidden(dd,p[3],p[2])); o[k]=f; return o
kg=L.window(g[0],.6)
def res(p,wt=None):
    m=-p[9]*sum(model(p,T+x) for x in(-.007,.007))/2; r=Y-m; w=1/(E**2*(1+(r/E/3)**2)); off=np.bincount(IS,r*w)/np.bincount(IS,w); a=(r-off[IS])/E; b=(g[1]-1+model(p,g[0]))/gs; return a if wt=='tess' else np.r_[a,b]
P0=np.array([L.EP+0.,L.P,.035,.035,.9,.02,.017,.05,0.,36.]); XS=np.array([.003,1e-5,.003,.003,.05,.005,.002,.02,.002,2]); LO=np.array([1520,9.79,.01,.01,.2,0,-.3,-.6,-.2,15]); HI=np.array([1523,9.81,.09,.09,2,.12,.3,.6,.2,80])
def fit(p,fix={},idx=None,n=80):
    fr=[i for i in range(10) if i not in fix]; p=np.clip(p,LO+1e-6,HI-1e-6)
    for i,v in fix.items(): p[i]=v
    def f(v): q=p.copy(); q[fr]=v; r=res(q); return r if idx is None else r[idx]
    try: s=least_squares(f,p[fr],bounds=(LO[fr],HI[fr]),x_scale=XS[fr],loss='cauchy',f_scale=3,max_nfev=n)
    except Exception: return 9e9,p
    p[fr]=s.x; return 2*s.cost,p
def st(a): s,fix=a; r=np.random.default_rng(s); q=P0.copy(); q[2:4]=r.uniform(.02,.055,2); q[4]=r.uniform(.6,1.4); q[5]=r.uniform(0,.05); q[7]=r.uniform(-.2,.2); q[9]=r.uniform(28,50); return fit(q,fix)
nT=len(T); ev=np.r_[(np.round((T-L.EP)/L.P*2)).astype(int),9000+np.round((g[0]-L.EP)/L.P*2).astype(int)]; UE=np.unique(ev); IE={u_:np.flatnonzero(ev==u_) for u_ in UE}
def bt(a): s,q=a; r=np.random.default_rng(s); return fit(q+r.normal(0,1,10)*XS,{},np.concatenate([IE[u_] for u_ in r.choice(UE,len(UE))]),30)[1]
if __name__=='__main__':
    print('TESS points near eclipses',nT,'Gaia',len(g[0]),'in windows',kg.sum(),'Gaia scatter %.4f'%gs); V={'full':{},'steady axis':{8:0.},'steady, round':{6:0.,7:0.,8:0.},'steady, no lopsided part':{7:0.,8:0.}}
    with Pool(9) as p:
        J=[(n,s) for n in V for s in range(9 if n!='full' else 18)]; R=p.map(st,[(s,V[n]) for n,s in J],chunksize=1); B={}
        for (n,_),r in zip(J,R): B.setdefault(n,[]).append(r)
        for n in B: B[n].sort(key=lambda v:v[0]); print(n,[round(v[0],1) for v in B[n][:5]]); [print('   ',' '.join('%s=%.5g'%w for w in zip(NM,v[1]))) for v in B[n][:3]]
        q=B['full'][0][1]; good=[v[1] for v in B['full'] if v[0]<B['full'][0][0]+4]; W=np.array(p.map(bt,[(s,good[s%len(good)]) for s in range(72)],chunksize=1))
    np.save('d/q.npy',q); np.save('d/W.npy',W); f=lambda v:np.array([v[2]+v[3],v[3]/v[2],v[4]*(v[3]/v[2])**2,np.hypot(v[6],v[7]),np.degrees(np.arctan2(v[7],v[6])),np.degrees(np.arccos(v[5])),np.degrees(v[8])]); X=np.array([f(v) for v in W])
    for i,n in enumerate(NM): print(n,'%.6g'%q[i],'95%% %.6g to %.6g'%tuple(np.percentile(W[:,i],[2.5,97.5])))
    for i,n in enumerate(['r1+r2','r2/r1','light ratio','e','w deg','incl','turn deg/yr']): print(n,'%.4g'%f(q)[i],'95%% %.4g to %.4g'%tuple(np.percentile(X[:,i],[2.5,97.5])))
    print('Gaia in windows: BTJD, light, orbit'); m=1-model(q,g[0])
    for i in np.flatnonzero((m<.995)|(g[1]<1-4*gs)): print('  %.3f %.3f+-%.3f %.3f  %s'%(g[0][i],g[1][i],g[2][i],m[i],'eclipse '+('A' if geom(q,g[0][i:i+1])[1][0]>0 else 'B')))
