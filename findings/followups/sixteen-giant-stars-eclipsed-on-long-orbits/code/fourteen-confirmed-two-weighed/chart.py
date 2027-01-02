"""Chart data: HD 60075 folded on 531.27 days, both eclipses, model in Gaia G."""
import numpy as np
from two import mk
s=mk('s01');q=np.genfromtxt('c_s01.csv',delimiter=',')[0][1:];l,co=s.light(q,True);P,T=q[:2];x=((s.t-T+P/2)%P)-P/2;r={}
for b,i in zip(s.B,s.ix):
    a=s.loss(q,s.t[i],b,q[s.n0+s.B.index(b)]);base=l[i]+2.5*np.log10(1-a);y=s.m[i]-base;k=(x[i]>-12)&(x[i]<112);r[b]=np.c_[x[i],y][k]
for n,bs in(('c_gaia',('GG',)),('c_asas',('AV','Ag'))):z=np.concatenate([r[b] for b in bs]);z=z[(abs(z[:,1])<.35)];z=z[(abs(z[:,0])<12)|(z[:,0]>85)];np.savetxt(n+'.csv',z[np.argsort(z[:,0])],fmt='%.3f',delimiter=',',header='x,y',comments='');print(n,len(z))
u=np.arange(-12,112,.25);a=s.loss(q,T+u,'GG',q[s.n0+s.B.index('GG')]);np.savetxt('c_mod.csv',np.c_[u,-2.5*np.log10(1-a)],fmt='%.3f',delimiter=',',header='x,y',comments='')
