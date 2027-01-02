"""Is the period 1.6677 days or twice that? Depth of even and odd main eclipses in every TESS sector, same formula."""
import pickle,numpy as np
from lc import P,T0
W=[]
for s,rad,t,ph,y,sd,dt,T in pickle.load(open('lc.pkl','rb')):
    if rad:continue
    E=np.round((t-T0)/P);z=abs((ph+.0015+.5)%1-.5)<.008;k=[(1-y[z&(E%2==o)].mean(),sd/np.sqrt((z&(E%2==o)).sum())) for o in(0,1)];d=k[0][0]-k[1][0];e=np.hypot(k[0][1],k[1][1]);W.append((d,e));print('sector %d even %.4f odd %.4f difference %+.4f +- %.4f'%(s,k[0][0],k[1][0],d,e))
W=np.array(W);w=W[:,1]**-2.;print('all sectors: difference %+.4f +- %.4f'%((W[:,0]*w).sum()/w.sum(),w.sum()**-.5))
