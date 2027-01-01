"""Clock refitted from the entry's light curve (trapezoid, dips drawn again), and the moment of the dip on 13 July 2005."""
import numpy as np
D=np.concatenate([np.genfromtxt(f'd/light_curve_{i}.csv',delimiter=',',names=True) for i in(1,2,3,4)]);t,y=D['bjd_tdb_minus_2454833'],D['relative_flux'];P0,T0=5.71165,902.520
H=[];Y=[];K=[]
for k in range(-140,125):
    c=T0+k*P0;u,v=np.searchsorted(t,(c-.5,c+.5));h,f=t[u:v]-c,y[u:v];o=abs(h)>.12
    if (abs(h)<.07).sum()<3 or min((o&(h<0)).sum(),(o&(h>0)).sum())<6:continue
    p=np.polyfit(h[o],f[o],1);H.append(h);Y.append(f-np.polyval(p,h));K.append(np.full(len(h),k))
h,f,k=map(np.concatenate,(H,Y,K));s=1.48*np.median(abs(f));g=abs(f)<5*s;h,f,k=h[g],f[g],k[g]
hk=.0102      # half a 29.4 min exposure
def shape(x,d,w=.150,r=.02):   # total length 3.6 h, edges r
    o=0
    for j in(-.75,-.25,.25,.75):o=o+np.clip((w/2-abs(x+j*hk))/r,0,1)/4
    return -d*o
dP=np.arange(-3e-4,3.01e-4,1.5e-5);dT=np.arange(-.03,.0301,.002);ks=np.unique(k);ix=np.searchsorted(ks,k)
A=np.zeros((len(dP),len(dT),len(ks)));B=A.copy()
for i,p in enumerate(dP):
    for j,q in enumerate(dT):m=shape(h-q-p*k,1.);A[i,j]=np.bincount(ix,m*f,len(ks));B[i,j]=np.bincount(ix,m*m,len(ks))
def best(w):
    a=(A*w).sum(-1);b=(B*w).sum(-1);g=np.where(a>0,a*a/b,0);i,j=np.unravel_index(g.argmax(),g.shape);return dP[i],dT[j],a[i,j]/b[i,j]
b=best(np.ones(len(ks)));rng=np.random.default_rng(1);S=np.array([best(np.bincount(rng.integers(0,len(ks),len(ks)),minlength=len(ks))) for _ in range(600)])
print('dips',len(ks),'period %.6f +- %.6f'%(P0+b[0],S[:,0].std()),'mid-dip BJD %.4f +- %.4f'%(2454833+T0+b[1],S[:,1].std()),'depth %.0f +- %.0f ppm'%(b[2]*1e6,S[:,2].std()*1e6))
n=round((2453565.14-2454833-T0)/P0);tt=lambda s:2454833+T0+n*P0+s[1]+n*s[0]
Q=np.array([tt(s) for s in S]);print('dip number',n,'on BJD_TDB %.4f'%tt(b),'68%% %.4f-%.4f'%tuple(np.percentile(Q,[16,84])),'95%% %.4f-%.4f'%tuple(np.percentile(Q,[2.5,97.5])),'+- %.2f h'%(Q.std()*24))
np.savetxt('d/mid.txt',Q);np.savetxt('d/midbest.txt',[tt(b)])
