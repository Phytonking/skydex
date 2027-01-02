"""Chart data: eclipse delays against the place in the 566-day orbit, and the delay from Gaia's orbit in both directions."""
import numpy as np,pickle
from delay import path,lin,m
R=dict(pickle.load(open('ecl.pkl','rb')));o=np.array([x[:4] for x in R[(0,1.5)][0]]);t,E,y=o[:,1],o[:,2],o[:,3];x=path(t,m);c=lin(t,E,y+x,np.full(len(t),.4),None)[0];b=c[0]+c[1]*(E-180)/180
ph=((t-m[3])/m[0])%1;k=np.argsort(ph);np.savetxt('c_obs.csv',np.c_[ph,y-b][k],fmt='%.4f',delimiter=',',header='phase,minutes',comments='')
g=np.linspace(0,1,60);p=path(m[3]+g*m[0],m)
for n,s in(('swapped',-1),('listed',1)):np.savetxt(f'c_{n}.csv',np.c_[g,s*p],fmt='%.4f',delimiter=',',header='phase,minutes',comments='')
for s in np.unique(o[:,0]):q=o[:,0]==s;print('sector %d phase %.2f seen %+.1f swapped %+.1f listed %+.1f min'%(s,ph[q].mean(),(y-b)[q].mean(),-x[q].mean(),x[q].mean()))
