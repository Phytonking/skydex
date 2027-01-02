"""Planted orbits at Gaia's dates: real leftovers put back in random order, axis at the old rate's place, the entry's place and elsewhere; does the fit return it?"""
from orbit import *
t,v,s=load();o=np.load('orb.npy');p,j=o[:6],o[6];r=v-rv(p,t,1.67);R=np.random.default_rng(5)
for w,rate in((169.5,1.67),(216.,2.628),(92.5,0.),(0.,1.67),(171.5,0.)):
    A=[]
    for _ in range(60):
        q=p.copy();q[2],q[3]=.16*np.cos(np.radians(w)),.16*np.sin(np.radians(w));y=rv(q,t,rate)+R.permutation(r);a=ew(fit(t,y,s,1.67,jit=j,x0=q)[0]);A.append((a[0],(a[1]-w+180)%360-180))
    A=np.array(A);print('planted axis %.1f: found %+.1f +- %.1f off, e %.3f +- %.3f'%(w,A[:,1].mean(),A[:,1].std(),A[:,0].mean(),A[:,0].std()))
