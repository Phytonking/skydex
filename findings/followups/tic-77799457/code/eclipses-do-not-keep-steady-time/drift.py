"""Is the drift real? The entry's own times, sun-corrected times, sector means, Gaia and ASAS-SN"""
import csv,numpy as np,phot as F
C={12:.02,39:-.06,65:.05,103:-.16}
def ls(X,T,w): b=np.linalg.lstsq(X*w[:,None],T*w,rcond=None)[0]; r=T-X@b; return b,(r*w)@(r*w),np.linalg.inv((X*w[:,None]).T@(X*w[:,None])),r
def both(name,N,K,T,S):
    w=1/S; o=np.ones(len(N)); X=np.c_[~K,K,N].astype(float); b,c,_,r=ls(X,T,w); b2,c2,V,_=ls(np.c_[X,N.astype(float)**2],T,w); s=np.sqrt(max(1,c2/(len(N)-4))); print('%s: %d times, steady chi2 %.1f, changing %.1f, bend %.2e +- %.1e'%(name,len(N),c,c2,b2[3],np.sqrt(V[3,3])*s)); return b,r
E0=[r for r in csv.DictReader(open('entry/77799457/events.csv'))]; N=np.array([int(r['cycle'])-188 for r in E0]); K=np.array([r['kind']=='B' for r in E0]); T=np.array([float(r['btjd']) for r in E0]); s=np.array([int(r['sector']) for r in E0])
b,c,V,r=ls(np.c_[~K,K,N,N**2].astype(float),T,np.ones(len(T))); sd=np.sqrt(c/(len(T)-4)); both('entry times',N,K,T,np.full(len(T),sd))
R=[l.split() for l in open('times.txt') if ' +- ' in l and l[:2] in('A ','B ')]; n=np.array([int(r[1]) for r in R]); k=np.array([r[0]=='B' for r in R]); t=np.array([float(r[2]) for r in R]); e=np.hypot([float(r[4]) for r in R],.6)/1440
sec=np.where(n<-150,12,np.where(n<-50,39,np.where(n<50,65,103))); t=t+np.array([C[x] for x in sec])/1440
b,r=both('ours, sun-corrected',n,k,t,e); both('  A only',n[~k],k[~k],t[~k],e[~k]) if 0 else None
for j,nm in ((~k,'A'),(k,'B')):
    X=np.c_[np.ones(j.sum()),n[j]]; q=ls(X.astype(float),t[j],1/e[j]); q2=ls(np.c_[X,n[j]**2].astype(float),t[j],1/e[j]); print('  only',nm,'steady %.1f changing %.1f bend %.2e +- %.1e'%(q[1],q2[1],q2[0][2],np.sqrt(q2[2][2,2])))
for x in (12,39,65,103): j=sec==x; print('  sector',x,'late by %.2f +- %.2f min (A %.2f, B %.2f)'%(np.average(r[j],weights=1/e[j]**2)*1440,1440/np.sqrt((1/e[j]**2).sum()),r[j&~k].mean()*1440,r[j&k].mean()*1440))
p=np.load('d/phot.npy')[0,1:].copy(); print('Gaia points in eclipse:'); d=F.D[4]
P=b[2]; p[1]=P; p[0]=b[0]
for a,y in zip(d[1],d[2]):
    ph=(a-p[0]+P/4)%P-P/4
    if abs(ph)<.14 or abs(ph-4.6994)<.15:
        g=np.arange(-20,20.1,.1)/1440; m=-F.lost(p,a-g,p[9]); m2=np.abs(m-y); print('  BTJD %.2f cycle %d phase %.3f flux %.3f model %.3f slope %.4f per min; best shift near 0: %.1f min'%(a,round((a-p[0]-ph)/P),ph,y,-F.lost(p,np.array([a]),p[9])[0],(m[210]-m[190])/2,g[m2.argmin()]*1440))
a=F.D[5]; q=p.copy()
yr=2014.94+a[1]/365.25
def cost(dt,j): m=F.lost(p,a[1][j]-dt,p[10])*(1-p[11]); z=((a[2][j]+m)/a[3][j])**2; return (9*np.log1p(z/9)).sum()
for lo,hi in ((-1500,500),(500,1500),(1500,2500),(2500,3500),(3500,4600)):
    j=(a[1]>lo)&(a[1]<hi); g=np.arange(-40,41,1.)/1440; c=np.array([cost(x,j) for x in g]); i=c.argmin(); ok=g[c<c.min()+1]*1440; print('ASAS-SN BTJD %d to %d: nights in eclipse %d, shift %.0f min (%.0f to %.0f)'%(lo,hi,(F.lost(p,a[1][j],p[10])>.02).sum(),g[i]*1440,ok.min(),ok.max()))
