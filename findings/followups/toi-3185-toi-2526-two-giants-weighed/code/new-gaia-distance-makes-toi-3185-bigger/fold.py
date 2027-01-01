"""Folded light for the chart: 20-minute bins and our fit"""
import numpy as np,fit as F,csv
from cfg import C as Q,S as NS
k,b,rho,T,P=(.0733,.893,.150,2355.30168,3.560123) if NS=='3185' else (.0843,.32,.404,2381.86910,8.011400); S=[g for g in F.segs('small') if F.EXP[g['s']]<1800]; c,R=F.chi(S,T,P,k,b,rho,*F.U,True); x=np.concatenate([g['t']-T-g['n']*P for g,*_ in R])*24; y=np.concatenate([g['y']/(g['X']@z) for g,_,z,_ in R]); s=np.concatenate([np.full(len(g['t']),g['sd']) for g,*_ in R]); q=np.abs(x)<5; j=np.floor(x[q]*3).astype(int)
w=csv.writer(open(f'p_fold{NS}.csv','w'),lineterminator='\n'); w.writerow(['hours','light','err'])
for i in np.unique(j): m=j==i; W=1/s[q][m]**2; w.writerow(['%.3f'%(i/3+1/6),'%.5f'%(100*np.average(y[q][m],weights=W)),'%.5f'%(100/np.sqrt(W.sum()))])
h=np.linspace(-5,5,121); w=csv.writer(open(f'p_fit{NS}.csv','w'),lineterminator='\n'); w.writerow(['hours','light']); w.writerows([['%.4f'%a,'%.5f'%(100*(1-v))] for a,v in zip(h,F.dip(h/24,k,b,rho,*F.U,600))])
n=int(np.ceil((4406.64-T)/P)); print('next dip BJD 2457000 + %.4f'%(T+n*P),'cycle',n)
