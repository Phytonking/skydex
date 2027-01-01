"""Folded light for the chart: 15-minute bins, our best fit, and the same dip at the size of the entry"""
import numpy as np,fit as F,csv
S=F.segs('small'); T,P=2329.7335,7.0925; k,b,rho=.0766,.819,.403; c,R=F.chi(S,T,P,k,b,rho,.25,.29,True); x=np.concatenate([g['t']-T-g['n']*P for g,_,_,_ in R])*24; y=np.concatenate([g['y']/(g['X']@z) for g,_,z,_ in R]); s=np.concatenate([np.full(len(g['t']),g['sd']) for g,*_ in R]); u=np.concatenate([np.full(len(g['t']),g['s']) for g,*_ in R])
q=(np.abs(x)<5)&(u!=10); w=csv.writer(open('p_fold.csv','w'),lineterminator='\n'); w.writerow(['hours','light','err']); j=np.floor(x[q]*4).astype(int)
for i in np.unique(j): m=j==i; W=1/s[q][m]**2; w.writerow(['%.3f'%(i/4+.125),'%.5f'%(100*np.average(y[q][m],weights=W)),'%.5f'%(100/np.sqrt(W.sum()))])
g=np.linspace(-5,5,161)
for n,a in (('p_ours',(k,b,rho)),('p_entry',(.0711,b,rho))):
    w=csv.writer(open(n+'.csv','w'),lineterminator='\n'); w.writerow(['hours','light']); w.writerows([['%.4f'%h,'%.5f'%(100*(1-v))] for h,v in zip(g,F.dip(g/24,*a,.25,.29,600))])
n=293; t=2457000+T+n*P; old=2459329.732281+n*7.0924883; from astropy.time import Time
e=np.hypot(.00079,n*5e-6)*1440; print('next dip (sun time, UTC)',Time(t,format='jd',scale='tdb').utc.iso,'+- %.1f min; TOI list says %.1f min earlier, +- %.1f'%(e,(t-old)*1440,np.hypot(.001118,n*1.66e-5)*1440))
