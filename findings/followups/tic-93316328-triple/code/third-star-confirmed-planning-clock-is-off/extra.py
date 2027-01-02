"""2026 camera by camera; the 1995-2026 parabola carried back to the plates; the finding's refit at the plates and ASAS-3."""
import numpy as np,pandas as pd
from seas import *
t,f,c=asas('g');B=blocks(t);k=np.bincount(B)[B]>=40;t,f,c=t[k],f[k],c[k];B=np.unique(B[k],return_inverse=True)[1];sh,co,r,g,d,sc=fit(t,f,c,B,lambda t:T0)
for q in np.unique(c[t>4050]):
    k=(t>4050)&(c==q)&g
    if k.sum()<30:continue
    s2=(d[k]**2).sum();print('2026 camera %s n %d clock %+.1f +- %.1f min off linear'%(q,k.sum(),(sh[B[k]]*d[k]**2).sum()/s2+(d[k]*r[k]).sum()/s2+1.37+.37,sc/s2**.5))
q=pd.read_csv('c_long.csv');m=q.t>-8000;x=(q.t-2000)/P0/1e4;p=np.polyfit(x[m],q.y[m],2,w=1/q.e[m])
import json;a=json.load(open('entry/anchored.json'));n=(q.t-T0)/P0;off=(a['epoch_min']+1.37)*0;ar=n*(a['P_in']-P0)*1440+.5*a['Pdot_d_per_cycle']*n*n*1440
print('year survey seen error | parabola of 1995-2026 | finding\'s refit without the wave (min, zero at 2019.5)')
for i in q.index[q.s.isin(['DASCH','ASAS3'])]:print('%.1f %s %+.1f +- %.1f | %+.1f | %+.1f'%(q.year[i],q.s[i],q.y[i],q.e[i],np.polyval(p,x[i]),ar[i]))
