"""Time of every single eclipse, by sliding the mean shape of its kind; straight lines and drift"""
import numpy as np,lc as L
from scipy.optimize import minimize_scalar
z=np.load('d/lc_c.npz'); q=L.S['c']; P=q['P']; R=[]
def shape(t,y,c): 
    x=np.concatenate([(t-c+P/2)%P-P/2]); g=np.linspace(-.25,.25,61); k=np.abs(x)<.26; m=np.array([np.median(np.r_[y[k][np.abs(np.abs(x[k])-abs(a))<.006]]) for a in g]); return g,np.convolve(np.pad(m,1,mode='edge'),[.25,.5,.25],'valid')
ok=z['s']!=102; t,y,s,e=z['t'][ok],z['y'][ok],z['s'][ok],z['e'][ok]
for name,c in (('A',q['A']),('B',q['A']+q['O'])):
    g,m=shape(t,y,c)
    for n in range(-195,150):
        T=c+n*P; k=np.abs(t-T)<.24
        if k.sum()<18: continue
        x,v,E=t[k]-T,y[k],e[k]
        if (x<-.03).sum()<6 or (x>.03).sum()<6: continue
        def f(d,i=slice(None)): M=np.interp(x[i]-d,g,m); X=np.c_[M,np.ones(len(M))]; b=np.linalg.lstsq(X,v[i],rcond=None)[0]; r=(v[i]-X@b)/E[i]; return (9*np.log1p(r*r/9)).sum()
        sol=lambda i=slice(None):minimize_scalar(lambda d:f(d,i),bounds=(-.03,.03),method='bounded').x
        r=np.random.default_rng(abs(n)); R.append((name,n,T+sol(),np.std([sol(r.integers(0,k.sum(),k.sum())) for _ in range(30)])))
if __name__=='__main__':
    for a in R: print('%s %d %.5f +- %.1f min'%(a[0],a[1],a[2],a[3]*1440))
    N=np.array([a[1] for a in R]); T=np.array([a[2] for a in R]); S=np.array([a[3] for a in R]); K=np.array([a[0]=='B' for a in R]); w=1/np.hypot(S,.0004)
    def ls(X): b=np.linalg.lstsq(X*w[:,None],T*w,rcond=None)[0]; r=T-X@b; c=(r*w)@(r*w); C=np.linalg.inv((X*w[:,None]).T@(X*w[:,None]))*max(1,c/(len(T)-X.shape[1])); return b,np.sqrt(np.diag(C)),c,r
    o=np.ones(len(N)); b,E,c,r=ls(np.c_[~K,K,N].astype(float)); print('one period: A %.5f B %.5f P %.7f +- %.7f chi2 %.1f of %d, rms %.2f min'%(*b,E[2],c,len(N)-3,r.std()*1440),'gap %.5f'%(b[1]-b[0]))
    b,E,c,r=ls(np.c_[~K,K,N,N*K].astype(float)); print('two periods: P(A) %.7f P(B)-P(A) %.7f +- %.7f chi2 %.1f; drift of gap %.2f +- %.2f min per year'%(b[2],b[3],E[3],c,b[3]*1440*365.25/P,E[3]*1440*365.25/P))
    b,E,c,r=ls(np.c_[~K,K,N,N.astype(float)**2]); print('changing period: chi2 %.1f, quadratic %.2e +- %.1e'%(c,b[3],E[3]))
