"""Chart: eclipse delays against the place in the 372.8-day orbit; the curve comes from the Gaia positions alone."""
import numpy as np
from strict4 import *
L=sect('an');G=Sky(load('X','d/an'));x=fitp(G,372.9,.27).x;z=G.lin(x[:3],x[3])[0];e=elements(z);w0=np.radians(e[2]);ex=e[0]/z[2]*np.sin(np.radians(e[1]))*499.005/60
sh=shape(x,w0,L[:,0]);w=1/L[:,2];A=np.c_[np.ones(len(L)),(L[:,0]-3000)/1000,L[:,3]]
B=np.c_[A,sh];q=np.linalg.lstsq(B*w[:,None],L[:,1]*w,rcond=None)[0];y=L[:,1]-A@q[:3];ph=((L[:,0]-x[2])/x[0])%1
with open('c_pts.csv','w') as f:
    f.write('phase,minutes\n');[f.write('%.4f,%.3f\n'%v) for v in zip(ph,y)]
with open('c_line.csv','w') as f:
    f.write('phase,minutes\n');[f.write('%.4f,%.3f\n'%(p,ex*shape(x,w0,np.array([x[2]+p*x[0]]))[0])) for p in np.linspace(0,1,101)]
for l,p,v in zip(L,ph,y):print('sector %d %s place %.3f late %+.2f +- %.2f, Gaia positions say %+.2f'%(l[4],('main','second')[int(l[3])],p,v,l[2],ex*shape(x,w0,np.array([x[2]+p*x[0]]))[0]))
