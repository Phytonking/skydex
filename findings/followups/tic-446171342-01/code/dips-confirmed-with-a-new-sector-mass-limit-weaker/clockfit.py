"""Own clock: best time of the dips in each sector and in all; straight-line fit; slow drift"""
import pickle,numpy as np
from cfg import S as CF,N
import dips as D
R=[r for r in pickle.load(open(f'd/scan_{N}.pkl','rb')) if r[1]=='small']; O=[]
for s,_,cs,a,g,e,p,t,y in R:
    c0=[x for x in D.T0+D.P*np.arange(-3,300) if t[0]<x<t[-1] and np.isfinite(g[np.argmin(abs(cs-x))])]; K=np.linalg.inv(D.cov(t,p)+4e6); h=np.arange(-.06,.0601,.0025); L=[]
    for d in h: m=-sum(D.sbin(t-x-d) for x in c0); k=K@m; L.append((k@y)**2/(k@m)/2)
    L=np.array(L); w=np.exp(L-L.max()); w/=w.sum(); mu=(w*h).sum(); sd=max(((w*(h-mu)**2).sum())**.5,.002); O.append((np.mean([round((x-D.T0)/D.P) for x in c0]),mu,sd)); print('S%d %d dips: %+.1f +- %.1f min from the clock of the entry'%(s,len(c0),mu*1440,sd*1440))
n,o,e=np.array(O).T; W=1/e**2; n0=(n*W).sum()/W.sum()
for k in (1,2):
    A=np.vander(n-n0,k+1)/e[:,None]; C=np.linalg.inv(A.T@A); z=C@(A.T@(o/e)); ch=((A@z-o/e)**2).sum(); print('degree',k,'chi2 %.1f for %d'%(ch,len(n)-k-1))
    if k==1: print('period %.7f +- %.7f d; middle of a dip BJD-2457000 %.5f +- %.5f (turn %d)'%(D.P+z[0],C[0,0]**.5,D.T0+round(n0)*D.P+z[1]+z[0]*(round(n0)-n0),C[1,1]**.5,round(n0)))
print('clock of the entry unchanged: chi2 %.1f for %d'%(((o/e)**2).sum(),len(n)))
