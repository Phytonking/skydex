"""Split halves of the Gaia data, and the chart: motion along the long axis of the sky orbit."""
import numpy as np
from outer import *
D=load('X','d/qx');s=S(D);x,_=s.best(511.);z,r,w=s.lin(x[:3],x[3]);a,i,om,O=elements(z)
for nm,k in(('odd passes',np.arange(len(D))%2==1),('even passes',np.arange(len(D))%2==0)):
    q=S(D[k]);n=minimize(lambda v:q.lnl(None,abs(v[0])+1e-4),[.1],method='Nelder-Mead');v,c=q.best(511.);zz,_,_=q.lin(v[:3],v[3]);print('%s (%d): gain %.1f, P %.1f e %.2f half axis %.3f mas i %.0f node %.0f'%(nm,k.sum(),n.fun-c,v[0],v[1],elements(zz)[0],*[elements(zz)[j] for j in(1,3)]))
t=s.t;ph=((t-x[2])/x[0])%1;u=(np.sin(np.radians(O)),np.cos(np.radians(O)))   # east, north of the long axis
p=s.s*u[0]+s.c*u[1];A=s.A(x[:3]);orb=A[:,5:]@z[5:]
def along(f):
    A1,B1=kepl(2*np.pi*f,x[1]);return (z[5]*A1+z[6]*B1)*u[0]+(z[7]*A1+z[8]*B1)*u[1]
k=abs(p)>.6;val=along(ph)+r/p;W=(p/np.hypot(s.e,.01))**2
print('passes along the long axis',k.sum())
with open('c_obs.csv','w') as h:
    h.write('place,mas\n')
    for j in np.where(k)[0][np.argsort(ph[k])]:h.write('%.3f,%.3f\n'%(ph[j],val[j]))
g=np.linspace(0,1,101)
with open('c_fit.csv','w') as h:h.write('place,mas\n'+''.join('%.2f,%.4f\n'%(f,along(f)) for f in g))
print('scatter around the orbit %.3f mas; highest and lowest of the orbit %.3f %.3f'%((val-along(ph))[k].std(),along(g).max(),along(g).min()))
