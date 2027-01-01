import numpy as np;from dyn import *
z=np.load('dyn.npz');Q,dO,i1,o,c,l,inc=[z[k] for k in('Q','dO','i1','o','c','l','inc')];ok=np.isfinite(c);print('runs',len(c),'usable',ok.sum(),'eclipse points',len(ec),'straight line chi2 %.1f'%chi(np.zeros((len(CYC),1)))[0][0])
i2=np.arccos(Q[:,9]);mu=np.degrees(np.arccos(np.cos(i1)*np.cos(i2)+np.sin(i1)*np.sin(i2)*np.cos(dO)))
for a in range(0,180,15):
    m=ok&(mu>=a)&(mu<a+15)
    if m.sum()>3:print('angle between orbits %d-%d: runs %d best chi2 %.1f, 10%% %.1f, median %.1f | 6-d tilt drifts by %.1f deg over the run'%(a,a+15,m.sum(),c[m].min(),np.percentile(c[m],10),np.median(c[m]),np.median(abs(inc[1]-inc[0])[m])))
