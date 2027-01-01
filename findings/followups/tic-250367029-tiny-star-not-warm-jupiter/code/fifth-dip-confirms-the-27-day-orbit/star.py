"""Width and mass of the star: Gaia DR4 distance, colour, K brightness (surface brightness rule of Kervella et al. 2004); mass from a main-sequence/subgiant rule compared with catalogues"""
import numpy as np
r=np.random.default_rng(1); N=100000
def width(G,x,K,plx,ep,A0): V=G+.02704-.01424*x+.2156*x**2-.01426*x**3; a=np.clip(r.normal(A0,.08,N),0,None); k=K+.04+r.normal(0,.023,N)-.11*a; v=V+r.normal(0,.03,N)-a; th=10**(.0755*(v-k)+.5170-.2*k+r.normal(0,.01,N)); return th/1000*(1000/r.normal(plx,ep,N))/2*215.03,V
for lab,A in (('no dust',0.),('dust 0.17 mag (Gaia DR3)',.17),('dust 0.35 mag',.35)):
    R,V=width(11.28142,.922675,9.727,2.542067,.009837,A); print('%-25s width %.3f +- %.3f Suns; density for 1.2 +- 0.1 Suns: %.3f +- %.3f'%(lab,R.mean(),R.std(),np.median(1.2/R**3),np.std(r.normal(1.2,.1,N)/R**3)))
print('distance %.1f pc (TESS catalogue 389.6)'%(1000/2.542067)); R,_=width(11.28142,.922675,9.727,2.542067,.009837,.17); np.save('d/R.npy',R[:20000])
