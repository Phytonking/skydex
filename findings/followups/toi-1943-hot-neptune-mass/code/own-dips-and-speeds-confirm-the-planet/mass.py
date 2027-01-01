"""Radius, mass and density from the dip chains and the swing; length of the dips against a stretched orbit"""
import numpy as np,fit as F
r=np.random.default_rng(5); q=lambda x,f='%.3g':(f+' (%s to %s)'%(f,f))%tuple(np.percentile(x,[50,16,84]))
for n,f in (('star density used','small_2_star'),('dips alone','small_2_free')):
    Z=np.load(f'd/post_{f}.npy'); Z=Z[r.integers(0,len(Z),40000)]; N=len(Z); k=Z[:,2]; a=F.aR(np.exp(Z[:,4]),F.P0); si=np.sqrt(1-(Z[:,3]/a)**2); print(n,'| size ratio',q(k,'%.4f'),'track',q(Z[:,3]),'star density',q(np.exp(Z[:,4])),'duration h',q(F.duration(k,Z[:,3],np.exp(Z[:,4])),'%.2f'))
    for nm,R,eR,M,eM in (('Gaia DR3 width, entry mass',.964,.03,.95,.09),('TOI list width, entry mass',.95,.05,.95,.09),('Gaia DR3 width and mass',.964,.03,.86,.05)):
        for kn,K,eK in (('own K',8.3,.4),('entry K',8.6,.5)):
            rp=k*r.normal(R,eR,N)*109.076; m=r.normal(K,eK,N)/28.4329*(F.P0/365.25)**(1/3)*r.normal(M,eM,N)**(2/3)*317.83/si; print('   %s, %s: radius %s, mass %s, density %s'%(nm,kn,q(rp,'%.2f'),q(m,'%.1f'),q(m/rp**3*5.514,'%.2f')))
    if 'alone' in n: rt=np.exp(Z[:,4]); print('star density from the dips / from the star: share of chain above 1.57 times 1.06 (stretch 0.15 with the near point at the dip): %.3f; longest dip for 1.06: %.2f h round, %.2f h with that stretch'%((rt>1.66).mean(),F.duration(.0303,0,1.06),F.duration(.0303,0,1.66)))
