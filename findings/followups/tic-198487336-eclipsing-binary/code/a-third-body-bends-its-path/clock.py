import numpy as np
from long import L,T0,PB
B=np.c_[np.ones(len(L)),(L[:,0]-3000)/1000,L[:,3]];u=B[:,1]
def f(A,k=slice(None)):
    w=1/L[k,2];z=np.linalg.lstsq(A[k]*w[:,None],L[k,1]*w,rcond=None)[0];C=np.linalg.inv((A[k]*w[:,None]).T@(A[k]*w[:,None])).diagonal()**.5;return (((L[k,1]-A[k]@z)*w)**2).sum(),z,C
for nm,A in(('steady',B),('bend',np.c_[B,u*u]),('third order',np.c_[B,u*u,u**3])):c,z,s=f(A);print(nm,'chi2 %.1f for %d'%(c,len(L)-A.shape[1]),np.round(z,2),np.round(s,2))
m=L[:,3]==0;s=~m;print('mean clock: P %.7f T0 BTJD %.4f'%(PB,T0));print('second eclipses: steady line chi2 %.1f for %d'%(f(B[:,:2],s)[0],s.sum()-2))
z=f(np.c_[B[:,:2],u*u,u**3],m)[1];d=L[s,1]-np.c_[B[:,:2],u*u,u**3][s]@z;print('second eclipses against the curve of the main ones: offset %.2f min, chi2 %.1f for %d'%(d.mean(),(((d-d.mean())/L[s,2])**2).sum(),s.sum()-1))
