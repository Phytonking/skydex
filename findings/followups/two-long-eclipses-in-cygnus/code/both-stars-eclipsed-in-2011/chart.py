"""Chart data: star two around its eclipses of 2011 (PTF), 2018 (ZTF red) and 2023 (ZTF red), folded on 878.115 days."""
import numpy as np
from fitb import data
d=data();x=((d.t-58359.229+439.06)%878.115)-439.06
for n,s,a,b in(('c_ptf','PR',55000,56500),('c_z18','Zr',58200,58500),('c_z23','Zr',60000,60300)):
    k=(d.s==s)&(d.t>a)&(d.t<b)&(abs(x)<16);o=np.c_[x[k],d.m[k]-(np.median(d.m[(d.s==s)]))];np.savetxt(n+'.csv',o[np.argsort(o[:,0])],delimiter=',',fmt='%.3f',header='x,y',comments='');print(n,k.sum())
