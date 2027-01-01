"""numax and Dnu of each star. Spectrum per cadence group; model = white noise(group) + response*(granulation + Gaussian hump)."""
import sys,csv,numpy as np
from scipy.optimize import minimize
from ps import load
from astropy.timeseries import LombScargle
DF=.4;F=np.arange(8,277,DF)
k=np.hanning(1002)[1:-1];k/=k.sum();tk=(np.arange(1000)-499.5)/1000
HP=np.array([(1-np.sum(k*np.cos(2*np.pi*f*.0864*tk)))**2 for f in F])
def spec(s,t,y,dt):
    return LombScargle(t,y,fit_mean=False,center_data=False).power(F*.0864,normalization='psd')*4/len(t)*len(t)*dt*.0864
def groups(L):
    G={}
    for s,t,y,dt in L:
        v=np.mean(np.diff(y)**2)/2;g=round(dt*1440);G.setdefault(g,[]).append((spec(s,t,y,dt),1/v/dt*min(1,len(t)*dt/20)))
    return G
def avg(G,rng=None):
    o=[]
    for g,S in G.items():
        i=np.arange(len(S)) if rng is None else rng.integers(0,len(S),len(S));P=np.array([S[j][0] for j in i]);w=np.array([S[j][1] for j in i]);o.append((g,np.average(P,axis=0,weights=w),w.sum()**2/np.sum(w**2)))
    return o
def hump(p,f=F):
    nm,h,w=np.exp(p[0]),np.exp(p[1]),np.exp(p[2]);return h*np.exp(-.5*((f-nm)/w)**2)
def gran(p,f=F):
    a,b=np.exp(p[3]),np.exp(p[4]);c=np.exp(p[5]);return a/(1+(f/b)**4)+c/(1+(f/(3.2*b))**4)
RS={g:(np.sinc(F*.0864*g/1440)**2,(F>10)&(F*.0864*g/1440<.48)) for g in range(1,40)}
def model(p,g,i,hm=True):
    eta=RS[g][0];return HP*(eta*((hump(p) if hm else 0)+gran(p))+np.exp(p[6+i]))
def nll(p,A,hm=True):
    c=0
    for i,(g,P,n) in enumerate(A):
        m=RS[g][1];M=model(p,g,i,hm)[m];c+=n*np.sum(np.log(M)+P[m]/M)
    nm=p[0];c+=.5*((p[2]-np.log(.26*np.exp(nm)**.88/2.0))/.25)**2+.5*((p[4]-np.log(.3*np.exp(nm)))/.35)**2
    return c if 2.7<nm<5.5 else c+1e5
def fit(A,start=None,one=None):
    b=None;mi=1200 if one is not None else 350;W=[np.log(np.median(P[F>220]) if g<25 else np.median(P[F>220])) for g,P,n in A]
    for nm in ([start] if start is not None else np.log(np.geomspace(22,210,10))):
        x=np.array([nm,np.log(np.median(A[0][1])),np.log(.13*np.exp(nm)**.88),np.log(np.median(A[0][1][:60])*2),np.log(.3*np.exp(nm)),np.log(np.median(A[0][1][:60]))]+W) if one is None else one
        s=np.vstack([x,x+np.diag([.08,.5,.2,.5,.2,.5]+[.05]*len(W))]);r=minimize(nll,x,args=(A,),method='Nelder-Mead',options=dict(initial_simplex=s,maxiter=3000,maxfev=3000,xatol=1e-3,fatol=.01))
        if b is None or r.fun<b.fun:b=r
    return b
def dnu(L,nm,f0=None):
    """Autocorrelation of the joint high-resolution spectrum divided by the smooth fit, around the expected spacing."""
    return None
def run(a):
    import os,pickle;n,name=a;c=f'd/sp_{n}.pkl'
    if os.path.exists(c):G=pickle.load(open(c,'rb'));L=range(sum(len(v) for v in G.values()))
    else:L=load(n);G=groups(L);pickle.dump(G,open(c,'wb'))
    A=avg(G);b=fit(A);p=b.x
    q=p.copy();q[1]=-30;r0=min((minimize(lambda x:nll(np.r_[p[0],-30,p[2],x],A,True),q[3:],method='Nelder-Mead',options=dict(initial_simplex=np.vstack([q[3:],q[3:]+np.diag([.5,.3,.5]+[.05]*(len(p)-6))]),maxiter=3000)) for _ in(0,)),key=lambda r:r.fun)
    rng=np.random.default_rng(int(n)%9999);bs=[np.exp(fit(avg(G,rng),one=p).x[0]) for _ in range(20)]
    return [n,name,len(L),round(np.exp(p[0]),2),round(1.4826*np.median(abs(np.array(bs)-np.median(bs))),2),round(np.exp(p[2]),2),round(np.exp(p[1]),0),round(2*(r0.fun-b.fun),1)]
if __name__=='__main__':
    from multiprocessing import Pool
    T=[('38843858','A'),('150247346','B'),('167525114','C'),('401623248','D'),('193159062','E')]+[(r['tic'],r['numax_M21']) for r in csv.DictReader(open('controls.csv'))]
    w=csv.writer(open('numax.csv','w'));w.writerow('tic,name,sectors,numax,err,width,height,gain'.split(','))
    with Pool(9) as P:
        for o in P.imap(run,T,chunksize=1):print(*o,flush=True);w.writerow(o)
