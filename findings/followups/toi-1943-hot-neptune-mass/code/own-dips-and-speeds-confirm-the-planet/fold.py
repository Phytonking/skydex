"""Folded light for the chart: 15-minute bins, our best fit, and the same dip at the size of the entry"""
import numpy as np,fit as F,csv
S=F.segs('small'); T,P=3091.69817,1.742570; k,b,rho=.0303,.50,1.066; c,R=F.chi(S,T,P,k,b,rho,.36,.24,True); x=np.concatenate([g['t']-T-g['n']*P for g,_,_,_ in R])*24; y=np.concatenate([g['y']/(g['X']@z) for g,_,z,_ in R]); s=np.concatenate([np.full(len(g['t']),g['sd']) for g,*_ in R]); u=np.concatenate([np.full(len(g['t']),g['s']) for g,*_ in R])
q=(np.abs(x)<4)&(u!=11); w=csv.writer(open('p_fold.csv','w'),lineterminator='\n'); w.writerow(['hours','light','err']); j=np.floor(x[q]*4).astype(int)
for i in np.unique(j): m=j==i; W=1/s[q][m]**2; w.writerow(['%.3f'%(i/4+.125),'%.5f'%(100*np.average(y[q][m],weights=W)),'%.5f'%(100/np.sqrt(W.sum()))])
g=np.linspace(-4,4,161)
for n,a in (('p_ours',(k,b,rho)),('p_entry',(.0313,b,rho))):
    w=csv.writer(open(n+'.csv','w'),lineterminator='\n'); w.writerow(['hours','light']); w.writerows([['%.4f'%h,'%.5f'%(100*(1-v))] for h,v in zip(g,F.dip(g/24,*a,.36,.24,600))])


