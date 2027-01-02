"""Chart data and dates for observers in 2027."""
import numpy as np
from joint import *
from astropy.time import Time
P2,A,far,st,sl=180.881,4.420,1608.999,-2.843,-.519
late=lambda d:st+sl*(d-1500)/1000+A*np.cos(2*np.pi*(d-far)/P2)
g=np.linspace(0,1,61);np.savetxt('c_fit.csv',np.c_[g,A*np.cos(2*np.pi*g)],fmt='%.3f',delimiter=',',header='phase,min',comments='')
np.savetxt('c_tess.csv',np.c_[((TB-far)/P2)%1,YB-st-sl*(TB-1500)/1000],fmt='%.3f',delimiter=',',header='phase,min',comments='')
# Gaia: delay of the visits in groups of the outer phase, at the steady clock of the fit
import gaia
ph=((t-far)/P2)%1;o=[]
for a in np.arange(0,1,1/8):
    k=OK&(ph>=a)&(ph<a+1/8);best=None
    T,d,L=setup(st+sl*(t-1500)/1000);o0=ofit((P2,1e-4,0.),full=True);l=o0[4];s=1/np.hypot(e_,.004);Z=[]
    for x in np.arange(-14,14.01,.1):TT,dd,LL=setup(st+sl*(t-1500)/1000+x);Z.append(((((f-LL@l)*s)[k])**2).sum())
    Z=np.array(Z);i=Z.argmin();x=np.arange(-14,14.01,.1);w=x[Z<Z.min()+1];o+=[(a+1/16,x[i])] if k.any() else [];print('Gaia, outer phase %.2f: %d visits, late %+.1f min (%+.1f to %+.1f), orbit %+.1f'%(a+1/16,k.sum(),x[i],w[0],w[-1],A*np.cos(2*np.pi*(a+1/16))))
np.savetxt('c_gaia.csv',o,fmt='%.3f',delimiter=',',header='phase,min',comments='')
for n in range(28,36):
    d=far+n/2*P2
    if 4300<d<4900:print('eclipses most',('late','early')[n%2],'around',Time(d+2457000,format='jd').iso[:10],'+-%.0f days: %+.1f min against the clock of the finding'%(n/2*.213,late(d)))
