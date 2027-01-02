"""Chart data: a piece of the LAMOST spectrum of 17 December 2018 with the best one-star and two-star fits."""
import numpy as np
from lam import *
S=load(702713072);b='R';y,e,_=S[b];g=np.exp(np.arange(np.log(R[b][0]),np.log(R[b][1]),DV/C));best=min(((fit(S,TS[o],'BR',True),o) for o in TP.obsid),key=lambda a:a[0].cost);one=min(((fit(S,TS[o],'BR',False),o) for o in TP.obsid),key=lambda a:a[0].cost)
def mod(p,o,two):
    t=TS[o][b][0];m=(1-p[2])*sh(t,p[0])+p[2]*sh(t,p[1]) if two else sh(t,p[0]);x=np.linspace(-1,1,len(y));A=np.column_stack([m-1,np.ones(len(y)),x,x*x,x**3]);w=1/np.hypot(e,.01);k=slice(25,-25);c=np.linalg.lstsq(A[k]*w[k,None],y[k]*w[k],rcond=None)[0];return A@c
m2,m1=mod(best[0].x,best[1],True),mod(one[0].x,one[1],False);k=(g>6490)&(g<6505);print('templates',best[1],one[1],best[0].x,one[0].x);print('scatter in this piece: two stars %.4f one star %.4f'%(np.std((y-m2)[k]),np.std((y-m1)[k])))
for n,v in(('c_obs',y),('c_two',m2),('c_one',m1)):np.savetxt(n+'.csv',np.c_[g,v][k],fmt='%.4f',delimiter=',',header='x,y',comments='')
