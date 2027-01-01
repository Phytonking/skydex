"""Do line width and calcium show the planets' periods? Same spot model and same test on the activity numbers; then the speeds with both activity numbers as extra columns"""
import csv,numpy as np
from multiprocessing import Pool
from gp import *
def get(i,col):
    R=[r for r in csv.DictReader(open(f'own_{i}.csv')) if float(r['e'])<3 and np.isfinite(float(r[col]))]; t=np.array([float(r['bjd']) for r in R]); a=np.array([float(r[col]) for r in R]); k=abs(a-np.median(a))<6*1.4826*np.median(abs(a-np.median(a))); n=np.floor(t-.2); u=np.unique(n); return np.array([t[n==x].mean() for x in u]),np.array([a[(n==x)&k].mean() if ((n==x)&k).any() else np.nan for x in u])
def job(a):
    i,c=a; t,y=get(i,c); k=np.isfinite(y); t,y=t[k],y[k]; s=y.std(); y=(y-y.mean())/s*3; I=np.array(['x' if i=='e' and z<2459500 else i for z in t]); e=np.full(len(t),.3); X=design(t,I); L,h=best(t,y,e,I,X); _,m,B=solve(t,y,e,I,h,X); g=np.random.default_rng(3); N=[]
    for q in range(2):
        z=[]
        for _ in range(1500): P=PL['bc'[q]][0]*np.exp(g.uniform(-.18,.18)); ph=g.uniform(0,P); Y=X.copy(); Y[:,q]=-np.sin(2*np.pi*(t-ph)/P); _,mm,BB=solve(t,y,e,I,h,Y); z.append(abs(mm[q]/BB[q,q]**.5))
        N.append(np.array(z))
    return f"{i} {c:9s} turn {np.exp(h[2]):.1f} d, life {np.exp(h[1]):.0f} d, size/noise {np.exp(h[0]-h[4]):.1f} | "+' | '.join(f"{'bc'[q]} {m[q]/B[q,q]**.5:+.1f} sigma (wrong orbits as strong: {(N[q]>=abs(m[q]/B[q,q]**.5)).mean():.2f})" for q in(0,1))
if __name__=='__main__':
    with Pool(8) as p:
        for l in p.imap(job,[('h','width'),('h','S'),('e','width'),('e','S'),('e','drs_fwhm')]): print(l,flush=True)
    for i in'he':
        t,v,e,I=load(i); X=design(t,I); A=[]
        for c in('width','S'): a=get(i,c)[1]; z=I=='x'; a[z]-=np.nanmean(a[z]) if z.any() else 0; a[~z]-=np.nanmean(a[~z]); A.append(np.nan_to_num(a/np.nanstd(a)))
        for nm,XX in(('plain',X),('with width and calcium',np.c_[X,np.array(A).T])): L,h=best(t,v,e,I,XX); _,m,B=solve(t,v,e,I,h,XX); print(i,nm,'K_b %.2f+-%.2f K_c %.2f+-%.2f'%(m[0],B[0,0]**.5,m[1],B[1,1]**.5),'width %.2f+-%.2f calcium %.2f+-%.2f m/s per spread'%(m[-2],B[-2,-2]**.5,m[-1],B[-1,-1]**.5) if XX is not X else '')
