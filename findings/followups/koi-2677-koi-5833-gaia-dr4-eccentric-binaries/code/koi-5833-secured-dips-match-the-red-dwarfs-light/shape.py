"""Dip shapes: the red dwarf goes behind the star (its light is lost) or crosses in front (starlight is lost). Speed across the star comes from the orbit."""
import sys,numpy as np
from scipy.optimize import least_squares,nnls
from multiprocessing import Pool
RS=695700.;H=3600.
R1={'2677':(1.80,.10),'5833':(1.60,.09)};R2={'2677':(.36,.02),'5833':(.235,.015)};LD=(.33,.28)
mu=(np.arange(40)+.5)/40
def inside(d,k):                     # share of a uniform small disc (radius k) lying on the big disc (radius 1)
    d=np.maximum(np.asarray(d,float),1e-9);o=np.zeros_like(d);o[d<=1-k]=1;m=(d>1-k)&(d<1+k);x=d[m]
    a=np.arccos(np.clip((x*x+k*k-1)/(2*x*k),-1,1));b=np.arccos(np.clip((x*x+1-k*k)/(2*x),-1,1));o[m]=(k*k*a+b-.5*np.sqrt(np.maximum(0,(-x+k+1)*(x+k-1)*(x-k+1)*(x+k+1))))/(np.pi*k*k);return o
def transit(d,k,n=12):               # limb-darkened star: sum over rings of the small disc (upper half only, the lower is the same)
    r=k*np.sqrt((np.arange(n)+.5)/n);t=np.pi*(np.arange(16)+.5)/16;X=d[:,None,None]+r[None,:,None]*np.cos(t);Y=r[None,:,None]*np.sin(t);q=X*X+Y*Y;c=np.sqrt(np.clip(1-q,0,1));I=np.where(q<1,1-LD[0]*(1-c)-LD[1]*(1-c)**2,0);return k*k*I.mean((1,2))/(1-LD[0]/3-LD[1]/6)
def load(n):X=np.load('dip%s.npy'%n);return X[abs(X[:,0])<24]
S3=np.array([-9.8,0,9.8])/60
def curve(kind,x,t0,b,k,r1,v,D):
    o=0
    for s in S3:
        y=(x+s-t0)*H*v/(r1*RS);d=np.hypot(y,b);o=o+(D*inside(d,k) if kind=='occ' else transit(d,k))
    return o/3
def run(a):
    kind,n,X,pr,seed=a;J=np.load('joint%s.npz'%n);v0,sv=J['vd'].mean(),J['vd'].std();best=None
    f=np.ones(len(X))
    def fun(p):
        t0,b,r1,r2,v,D=p;m=curve(kind,X[:,0],t0,abs(b),r2/r1,r1,v,D*1e-6);z=(X[:,1]+m)/X[:,2]
        return np.r_[z,(r1-R1[n][0])/R1[n][1],(v-v0)/sv,(r2-R2[n][0])/R2[n][1] if pr else 0]
    for b in((.3,.6,.75,.9,1.0) if kind=='occ' else (.5,.9,1.02,1.08,1.14,1.2)):
        for k in((R2[n][0],) if pr else (.06,.2,.5)):
            try:r=least_squares(fun,[0,b,R1[n][0],k,v0,1600 if n=='2677' else 780],x_scale=[.1,.05,.1,.03,2,50],bounds=([-3,0,.8,.005,10,10],[3,2,3,1.5,90,1e5]),max_nfev=80)
            except ValueError:continue
            if best is None or r.cost<best.cost:best=r
    run.data=float((best.fun[:len(X)]**2).sum());return 2*best.cost,best.x,len(X),run.data
def binned(X,w=.5):
    b=np.floor(X[:,0]/w);o=[]
    for u in np.unique(b):m=b==u;W=1/X[m,2]**2;o.append((np.average(X[m,0],weights=W),np.average(X[m,1],weights=W),1/np.sqrt(W.sum())))
    return np.array(o)
if __name__=='__main__':
    T=[]
    for n in R1:
        X=load(n)[:,:3]
        for kind in('occ','tr'):
            for pr in(1,0):T.append((kind,n,X if kind=='occ' else binned(X),pr,0));T.append((kind,n,binned(X),pr,0)) if kind=='occ' else 0
    with Pool(8) as p:O=p.map(run,T,1)
    for t,(c,x,N,dc) in zip(T,O):
        k=x[3]/x[2];print(t[1],{'occ':'red dwarf behind','tr':'red dwarf in front'}[t[0]],'size of companion %s'%('from its mass' if t[3] else 'free'),'points %d chi2 %.1f (light alone %.1f)'%(N,c,dc),'mid %.2f h b %.3f R1 %.2f R2 %.3f v %.1f'%tuple(x[:5]),'light %.0f ppm, fully hidden: %s'%(x[5],abs(x[1])+k<1) if t[0]=='occ' else '')
