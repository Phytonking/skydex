import numpy as np
from orbit import rvx,eso,gaia,P,T0
q=np.load('orb.npy');t,v,H=eso();tg,vg,sg=gaia();x=lambda t:((t-T0)/P)%1
def w(n,a,b):open(n,'w').write('turn,kms\n'+''.join('%.4f,%.2f\n'%z for z in sorted(zip(a,b))))
g=np.arange(0,1.0001,.01);w('c_line.csv',g,rvx(*q[:3],0,T0+g*P));w('c_eso.csv',x(t),v-np.where(H,q[5],q[4]));w('c_gaia.csv',x(tg),vg-q[3])
