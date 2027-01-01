"""Radius, mass, density and surface gravity of the planet from the dip chains and the swing"""
import numpy as np,sys,fit as F
r=np.random.default_rng(5); q=lambda x,f='%.3g':(f+' (%s to %s)'%(f,f))%tuple(np.percentile(x,[50,16,84]))
for n,f in (('small, star density used','small_2_star'),('large, star density used','large_2_star'),('small, dips alone','small_2_free')):
    Z=np.load(f'd/post_{f}.npy'); Z=Z[r.integers(0,len(Z),40000)]; N=len(Z); k=Z[:,2]; a=F.aR(np.exp(Z[:,4]),F.P0); si=np.sqrt(1-(Z[:,3]/a)**2)
    print(n,'| size ratio',q(k,'%.4f'),'track',q(Z[:,3]),'duration h',q(F.duration(k,Z[:,3],np.exp(Z[:,4])),'%.2f'))
    for nm,R,eR,M,eM in (('TIC/entry star',1.176,.059,1.03,.10),('Gaia DR3 star',1.182,.035,.94,.05),('small star',1.08,.03,1.03,.05)):
        for kn,K,eK in (('entry K',11.3,1.0),):
            Rs=r.normal(R,eR,N); Ms=r.normal(M,eM,N); Kv=r.normal(K,eK,N); rp=k*Rs*109.076; m=Kv/28.4329*(F.P0/365.25)**(1/3)*Ms**(2/3)*317.83/si; rho=m/rp**3*5.514; g=2*np.pi/(F.P0*86400)*Kv*a**2/k**2/si
            print('   %s, %s: radius %s Earths, mass %s Earths, density %s g/cm3 | gravity from light and swing only %s m/s2'%(nm,kn,q(rp,'%.2f'),q(m,'%.1f'),q(rho,'%.3f'),q(g,'%.2f')))
