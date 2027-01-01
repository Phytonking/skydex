"""Folded light for the chart: 15-minute bins, our best fit, and the same dip at the size of the entry"""
import numpy as np,fit as F,csv
S=F.segs('small'); T,P=3037.17287,3.779523; k,b,rho=.0494,.27,.61; c,R=F.chi(S,T,P,k,b,rho,.31,.27,True); x=np.concatenate([g['t']-T-g['n']*P for g,_,_,_ in R])*24; y=np.concatenate([g['y']/(g['X']@z) for g,_,z,_ in R]); s=np.concatenate([np.full(len(g['t']),g['sd']) for g,*_ in R]); u=np.concatenate([np.full(len(g['t']),g['s']) for g,*_ in R])
q=(np.abs(x)<5)&(u!=9); w=csv.writer(open('p_fold.csv','w'),lineterminator='\n'); w.writerow(['hours','light','err']); j=np.floor(x[q]*4).astype(int)
for i in np.unique(j): m=j==i; W=1/s[q][m]**2; w.writerow(['%.3f'%(i/4+.125),'%.5f'%(100*np.average(y[q][m],weights=W)),'%.5f'%(100/np.sqrt(W.sum()))])
g=np.linspace(-5,5,161)
for n,a in (('p_ours',(k,b,rho)),('p_entry',(.0466,b,rho))):
    w=csv.writer(open(n+'.csv','w'),lineterminator='\n'); w.writerow(['hours','light']); w.writerows([['%.4f'%h,'%.5f'%(100*(1-v))] for h,v in zip(g,F.dip(g/24,*a,.31,.27,600))])


