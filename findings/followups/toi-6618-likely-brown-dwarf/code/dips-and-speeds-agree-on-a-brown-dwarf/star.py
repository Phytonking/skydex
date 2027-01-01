"""Width of TOI-6618 from colour, brightness and the Gaia DR4 distance (surface brightness rule of Kervella et al. 2004)"""
import numpy as np
r=np.random.default_rng(1); N=200000; G,x,K,plx,ep,A0=11.6434,.6734,10.543,1.86908,.00497,.10
V=G+.02704-.01424*x+.2156*x**2-.01426*x**3; a=np.clip(r.normal(A0,.08,N),0,None); k=K+.04+r.normal(0,.023,N)-.11*a; v=V+r.normal(0,.03,N)-a; d=1000/r.normal(plx,ep,N); R=10**(.0755*(v-k)+.5170-.2*k+r.normal(0,.01,N))/1000*d/2*215.03
print('distance %.0f pc (TESS catalogue 511), width %.2f +- %.2f Suns; catalogue 1.90, moved to the new distance %.2f'%(np.median(d),R.mean(),R.std(),1.903*np.median(d)/511.417))
for M,e in ((1.2,.14),(1.36,.06)): q=r.normal(M,e,N)/R**3; print('density for %.2f Suns of mass: %.3f +- %.3f'%(M,np.median(q),q.std()))
