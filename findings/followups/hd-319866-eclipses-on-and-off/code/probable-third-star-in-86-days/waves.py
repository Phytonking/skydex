"""Waves of a pulsating star and the eclipses fitted together. Frequencies come from sectors 91-93 joined (and, apart, from every sector); then all eclipses are timed with the waves in the model."""
import numpy as np,pickle,sys
from multiprocessing import Pool
from lc import raw,P
from times import har,T0
from scipy.optimize import least_squares
def segs(t):
    b=np.where(np.diff(t)>.4)[0];return [q for q in np.split(np.arange(len(t)),b+1) if np.ptp(t[q])>2.]
def get(s,rad=1.5):
    t,f,b=raw(s,rad);f=f/np.median(f);k=np.concatenate(segs(t));return t[k],f[k]
def trend(t):
    C=[]
    for q in segs(t):
        u=(t[q]-t[q].mean())/(np.ptp(t[q])/2)
        for j in range(3):a=np.zeros(len(t));a[q]=u**j;C.append(a)
    return np.array(C).T
def wv(t,F):a=2*np.pi*np.outer(t-3800,F);return np.c_[np.cos(a),np.sin(a)]
def solve(A,f,it=6):
    ok=np.ones(len(f),bool)
    for _ in range(it):
        N=A[ok].T@A[ok];c=np.linalg.solve(N+1e-7*len(f)*np.eye(len(N)),A[ok].T@f[ok]);r=f-A@c;sd=1.48*np.median(abs(r[ok]));ok=abs(r)<5*sd
    return c,r,ok,sd
def binary(t):return har((t-T0)/P)[:,1:]
def joint(D,F):
    """all sectors of D share the frequencies AND the waves; every sector has its own binary curve and trend"""
    n=sum(len(t) for t,f in D);B=[]
    i=0
    for t,f in D:
        A=np.c_[binary(t),trend(t)];X=np.zeros((n,A.shape[1]));X[i:i+len(t)]=A;B.append(X);i+=len(t)
    T=np.concatenate([t for t,f in D]);return np.concatenate(B,1),T,np.concatenate([f for t,f in D])
def search(D,n,lo=.3,hi=6.,step=.002,show=True):
    B,T,f=joint(D,[]);F=[];out=[];G=np.arange(lo,hi,step)
    Q,_=np.linalg.qr(B)
    for i in range(n):
        A=np.c_[B,wv(T,F)] if F else B;c,r,ok,sd=solve(A,f);y=np.where(ok,r,0);a=abs(np.exp(-2j*np.pi*np.outer(G,T))@y)*2/ok.sum();a0=a.copy();a[[bool(np.any(abs(np.array(F+[-9.])-x)<(.006 if len(D)>1 else .03))) for x in G]]=0;j=a.argmax();a=np.where(a>0,a,a0);h=(abs(G-G[j])<1)&(abs(G-G[j])>.05);out.append((G[j],a[j],a[j]/np.median(a[h])));F.append(G[j])
        if i%4==3 or i==n-1:
            # polish the frequencies together
            g=slice(None,None,3);c,r,ok,sd=solve(np.c_[B,wv(T,F)],f);q,_=np.linalg.qr(B[g]*ok[g,None]);yy=(f[g]*ok[g]);yy=yy-q@(q.T@yy)
            def res(x):
                W=wv(T[g],x)*ok[g,None];W=W-q@(q.T@W);return yy-W@np.linalg.lstsq(W,yy,rcond=None)[0]
            F=list(least_squares(res,F,x_scale=.003,bounds=(np.array(F)-.02,np.array(F)+.02),max_nfev=12).x)
    c,r,ok,sd=solve(np.c_[B,wv(T,F)],f);w=c[B.shape[1]:];m=len(F);amp=np.hypot(w[:m],w[m:]);return np.array(F),amp,out,sd,r[ok].std()
def one(a):
    k,S,n=a;return k,S,search([get(s) for s in S],n)
if __name__=='__main__':
    J=[('91-93',(91,92,93),16)]+[(str(s),(s,),8) for s in(12,39,66,91,92,93)]
    R={}
    with Pool(7) as p:
        for k,S,(F,a,o,sd,rs) in p.imap(one,J,1):
            R[k]=(F,a,o,sd,rs);i=np.argsort(-a);print('sectors',k,'| left %.5f |'%rs,'  '.join('%.4f/d %.2f%%'%(F[j],100*a[j]) for j in i),flush=True)
    pickle.dump(R,open('waves.pkl','wb'))
