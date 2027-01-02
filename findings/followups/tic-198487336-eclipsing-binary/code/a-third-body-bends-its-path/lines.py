"""Chart: eclipse times against a steady clock, with a plain bend (no orbit)."""
import numpy as np
from long import L
B=np.c_[np.ones(len(L)),(L[:,0]-3000)/1000,L[:,3]];A=np.c_[B,B[:,1]**2];w=1/L[:,2];z=np.linalg.lstsq(A*w[:,None],L[:,1]*w,rcond=None)[0];yr=lambda t:2014.5+(t+2457000-2456839)/365.25
for nm,h in(('c_main.csv',0),('c_second.csv',1)):
    f=open(nm,'w');f.write('year,minutes\n')
    for l in L[L[:,3]==h]:f.write('%.3f,%.3f\n'%(yr(l[0]),l[1]-z[2]*h));print('sector %d %s %.2f late %+.2f +- %.2f'%(l[4],('main','second')[h],yr(l[0]),l[1]-z[2]*h,l[2]))
    f.close()
f=open('c_line.csv','w');f.write('year,minutes\n')
for t in np.linspace(1680,3400,80):u=(t-3000)/1000;f.write('%.3f,%.3f\n'%(yr(t),z[0]+z[1]*u+z[3]*u*u))
