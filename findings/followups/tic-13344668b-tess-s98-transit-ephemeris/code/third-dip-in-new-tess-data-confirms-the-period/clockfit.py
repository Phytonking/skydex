"""New clock from the three dips, next dips, and which other periods survive"""
import numpy as np, clock, sys
T=np.array([2458445.04607,2460991.26600,2461274.18371]); S=np.array([.0014,.0042,.0014]); n=np.array([0,18,20.])
def lin(T,S,n): A=np.c_[np.ones(len(n)),n-20]; W=1/S**2; C=np.linalg.inv((A.T*W)@A); p=C@((A.T*W)@T); return p,C,(((T-A@p)/S)**2).sum()
p,C,c=lin(T,S,n); print('P = %.5f +- %.5f d, dip 20 at %.5f +- %.5f, chi2 %.2f for 1 free'%(p[1],C[1,1]**.5,p[0],C[0,0]**.5,c)); print('entry: dip 20 at %.5f +- %.5f; seen minus said %.1f +- %.1f min'%(2458445.0456+20*141.45682,.0030,(T[2]-(2458445.0456+20*141.45682))*1440,np.hypot(.0030,S[2])*1440))
import datetime as dt
for k in range(21,26):
    t=p[0]+(k-20)*p[1]; e=np.sqrt(C[0,0]+(k-20)**2*C[1,1]+2*(k-20)*C[0,1]); l=clock.corr(np.array([t]),78.719797,-29.729624)[0]
    u=t-l-69.184/86400; d=dt.datetime(2000,1,1,12)+dt.timedelta(days=float(u)-2451545); print('dip %d BJD_TDB %.5f +- %.5f (%.1f min) = %s UTC on Earth, sun light time %.1f s'%(k,t,e,e*1440,d.strftime('%Y-%m-%d %H:%M:%S'),l*86400))
print('periods 282.917/m: dips expected inside good data, away from the three seen')
B=2*p[1]
for m in range(1,40):
    P=B/m; miss=0;hit=[]
    for s in (5,32,98,106,107,108,109):
        z=np.load(f'd/lc_{s}.npz'); ok=z['q']==0; t=z['t'][ok]+2457000; h=np.median(np.diff(t))
        for k in range(int(np.ceil((t[0]-T[2])/P)),int((t[-1]-T[2])/P)+1):
            c=T[2]+k*P
            if min(abs(T-c))<.1: continue
            w=np.abs(t-c)<.06
            if w.sum()*h>.06: miss+=1; y=z['mid'][ok]; g=(np.abs(t-c)>.09)&(np.abs(t-c)<.35); q=np.polyfit(t[g]-c,y[g]/np.median(y[g]),1); hit.append('S%d %.2f%%'%(s,100*(1-np.median(y[w]/np.median(y[g])/np.polyval(q,t[w]-c)))))
    if miss==0 or m<=8: print(' m=%d P=%.3f: %d expected dips'%(m,P,miss),', '.join(hit[:5]))
