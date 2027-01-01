"""Length and depth of the eclipses sector by sector (own times held)."""
from ecl import *
Z=np.load('ecl.npy');PN=.35297
for s in S:
    b=[]
    for w in np.arange(.110,.181,.002):
        c=0;n=0;dp=[]
        for x,y,A,cad in prep(s,w,PN):
            q=[(r[1],r[2]/1440) for r in Z if r[0]==s and x[0]<T1+r[1]*P1<x[-1]]
            if not q:continue
            B=np.hstack([A]+[-shape(x-T1-e*P1-z,w,.045,cad)[:,None] for e,z in q]);r=y-B@np.linalg.lstsq(B,y,rcond=None)[0];k=abs(r)<5*1.48*np.median(abs(r));cc=np.linalg.lstsq(B[k],y[k],rcond=None)[0];r=y[k]-B[k]@cc;c+=(r**2).sum()/(1.48*np.median(abs(r)))**2;dp+=list(cc[-len(q):])
        b.append((c,w,np.mean(dp),np.std(dp)/len(dp)**.5))
    m=min(b);g=[x[1] for x in b if x[0]<m[0]+1];print('S%d length %.3f d (%.3f to %.3f), depth %.3f+-%.3f%%'%(s,m[1],g[0]-.001,g[-1]+.001,100*m[2],100*m[3]))
