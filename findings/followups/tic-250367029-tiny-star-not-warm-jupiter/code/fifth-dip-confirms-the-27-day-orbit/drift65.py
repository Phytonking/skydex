"""Sector 65 again: (1) planted dips with the same short run-in as the real one, including places just after the other gaps; (2) the real dip with other trends and windows"""
import numpy as np, drift as D
from multiprocessing import Pool
import share as H
T=D.TT[65]
def pic(S,T,plant,lo,hi,deg):
    t,q,F,X0,Y0,w,b=S; yy,xx=H.yy,H.xx; x=t-T; i=q&(np.abs(x)<.14); o=q&(np.abs(x)>.23)&(x>-lo)&(x<hi); n=1/np.median(np.diff(t))
    if (o&(x<0)).sum()<.8*(lo-.23)*n or (o&(x>0)).sum()<.8*(hi-.23)*n or i.sum()<.9*.28*n: return
    X=np.vander(x[o],deg+1); G=F[o].reshape(o.sum(),-1); co=np.linalg.lstsq(X,G,rcond=None)[0]; d=(np.vander(x[i],deg+1)@co-F[i].reshape(i.sum(),-1)).mean(0).reshape(15,15); sd=((G-X@co).std(0)*np.sqrt(1/i.sum()+3/o.sum())).reshape(15,15)
    if plant: d=d+.0035*b[0]*H.g(b[1],b[2],b[3])
    f=lambda c:H.g(c[1],c[2],b[3]); a=D.least_squares(lambda p:((p[0]*f(p)+p[3]+p[4]*(xx-7)+p[5]*(yy-7)-d)/sd)[w],[.0035*b[0],b[1],b[2],0,0,0],x_scale=[.0005*b[0],.1,.1,1,1,1]).x; return np.hypot(a[1]-b[1],a[2]-b[2]),a[0]/b[0]*100
def job(a):
    lo,hi,deg=a; S=D.setup(65); t=S[0][S[1]]; r=np.random.default_rng(5); real=pic(S,T,0,lo,hi,deg); g=np.where(np.diff(t)>.1)[0]; near=[t[j+1]+.516+d for j in np.r_[-1,g] for d in np.arange(0,.31,.05) if abs(t[j+1]+.516-T)>.6]; P=[pic(S,c,1,lo,hi,deg) for c in r.uniform(t[0]+.5,t[-1]-.5,90) if abs(c-T)>1]; Q=[pic(S,c,1,lo,hi,deg) for c in near]; return a,real,np.array([p for p in P if p]),np.array([p for p in Q if p])
if __name__=='__main__':
    with Pool(6) as p:
        for a,r,P,Q in p.map(job,[(.5,.7,2),(.5,.7,1),(.5,.5,1),(.5,.5,2),(.45,.9,1),(.45,.9,2)]): print('before %.2f d, after %.2f d, trend degree %d: real dip %.2f pixel off, depth %.2f%% | %d planted anywhere: middle %.2f, highest %.2f, as far off as the real one %d |'%(*a,*r,len(P),np.median(P[:,0]),P[:,0].max(),(P[:,0]>=r[0]).sum()),'planted right after a gap:',np.round(Q[:,0],2) if len(Q) else 'none')
