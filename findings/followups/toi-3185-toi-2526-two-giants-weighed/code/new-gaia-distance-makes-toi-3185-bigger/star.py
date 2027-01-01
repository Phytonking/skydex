"""Width of both stars from their colour, brightness and the Gaia DR4 distance (surface brightness rule of Kervella et al. 2004), with the old distance of the TESS catalogue for comparison"""
import numpy as np
r=np.random.default_rng(1); N=100000
for n,G,x,K,plx,ep,A0,dT,RT,M in (('TOI-3185',11.5055,.6416,10.427,1.5605,.0086,.12,554.95,1.928,1.5),('TOI-2526',11.4965,.8099,10.093,3.2783,.0083,.04,302.15,1.291,1.03),('check: TOI-1036',10.7521,.8566,None,5.4425,.0065,.07,184.0,1.176,1.0)):
    if K is None: continue
    V=G+.02704-.01424*x+.2156*x**2-.01426*x**3; a=np.clip(r.normal(A0,.08,N),0,None); k=K+.04+r.normal(0,.023,N)-.11*a; v=V+r.normal(0,.03,N)-a; th=10**(.0755*(v-k)+.5170-.2*k+r.normal(0,.01,N)); d=1000/r.normal(plx,ep,N); R=th/1000*d/2*215.03; print('%s distance %.0f pc (TESS catalogue %.0f), width %.2f +- %.2f Suns; catalogue %.2f, the same moved to the new distance %.2f; density for %.2f Suns of mass %.3f +- %.3f'%(n,np.median(d),dT,R.mean(),R.std(),RT,RT*np.median(d)/dT,M,np.median(M/R**3),np.std(r.normal(M,.09,N)/R**3)))
