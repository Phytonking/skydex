"""Size of both stars together from brightness, color and distance (no eclipse used), against the eclipse fit."""
import csv,numpy as np
from geo import q
g=np.random.default_rng(1);n=20000;tm=next(csv.DictReader(open('tm.csv')));s=next(csv.DictReader(open('g.csv')));x,G=float(s['bp_rp']),float(s['phot_g_mean_mag']);V=G-(-.02704+.01424*x-.2156*x*x+.01426*x**3);Ks=float(tm['ks_m'])
eb=g.uniform(0,.05,n);K=Ks+g.normal(0,float(tm['ks_msigcom']),n)-.35*eb;Vo=V+g.normal(0,.03,n)-3.1*eb;th=10**(.0755*(Vo-K)+.5170-.2*K)*(1+g.normal(0,.02,n));par=g.normal(4.6926,.0148,n);R=th*.5*4.8481e-9*(1000/par)*3.0857e13/695700
print('V %.2f K %.2f, sqrt(R1^2+R2^2) from light and distance'%(V,Ks),q(R))
Z=np.load('chain.npy');E=np.hypot(Z[:,5],Z[:,6]);print('from the eclipse and the speeds',q(E));d=E.mean()-R.mean();print('difference %.3f = %.1f errors'%(d,d/np.hypot(E.std(),R.std())))
