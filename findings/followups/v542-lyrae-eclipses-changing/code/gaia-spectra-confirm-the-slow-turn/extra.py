"""Checks: spectra taken during eclipses left out; halves of the years; the rate from the 1970 angle; sizes and light; the entry's model values for 2017.5."""
import sys;sys.path.insert(0,'entry')
from orbit import *
from eclipse_model import FIT,centres,sep
t,v,s=load();o=np.load('orb.npy');p,j=o[:6],o[6]
d,z=sep(t,FIT);k=d>FIT['r1']+FIT['r2'];print('spectra during eclipses',(~k).sum(),'of',len(t));q=fit(t[k],v[k],s[k],1.67,jit=j,x0=p)[0];print('without them: e %.3f axis %.1f K %.1f'%(*ew(q),q[4]))
m=np.median(t)
for n,h in(('first half',t<m),('second half',t>=m)):q=fit(t[h],v[h],s[h],1.67,jit=j,x0=p)[0];print('%s, mean year %.1f: e %.3f axis %.1f'%(n,2017.5+(t[h].mean()-Y0)/365.25,*ew(q)))
print("entry's model in 2017.5: axis %.1f, e %.3f, light of the companion %.1f%%"%(FIT['w0']-FIT['wd']*(FIT['tref']-Y0)/365.25,FIT['e'],100*FIT['l2']))
for n,w,e in(('single-star speeds',171.4,2.4),('both stars together',174.7,4.)):print('rate from 92.5 (+-5 assumed) in 1970.5 to %s %.1f: %.2f +- %.2f deg/yr; from 15 in 1941.0: %.2f'%(n,w,(w-92.5)/47,np.hypot(e,5)/47,(w-15)/76.5))
M=6.13;a=4.208*2.91154**(2/3)*M**(1/3);print('distance %.1f solar radii; sizes %.2f and %.2f from the relative sizes of the entry'%(a,FIT['r1']*a,FIT['r2']*a))
