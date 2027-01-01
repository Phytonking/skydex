"""Why is the transit so long? Star size from Gaia, longest transit on a round orbit, how stretched the orbit must be and how likely that is, and which hidden star could do it."""
import numpy as np
from scipy.optimize import brentq
r=np.random.default_rng(1);n=400000;P=15.7454;G=6.674e-11;Ms,Rs=1.98847e30,6.957e8
for nm,zp in(('Gaia zero point 0.057',.0567),('zero point 0.03',.03)):
    plx=r.normal(.98281+zp,.012,n);AG=np.clip(r.normal(.14,.06,n),0,None);Te=r.normal(5950,100,n);L=10**(.4*(4.74-(13.2317-5*np.log10(100/plx)-AG+.05)));R=L**.5*(5772/Te)**2;M=np.clip(r.normal(1.25,.1,n),.9,1.6);rho=M/R**3
    a=(G*M*Ms*(P*86400)**2/4/np.pi**2)**(1/3)/Rs/R;k=.0125;T=P*24/np.pi*np.arcsin(np.minimum((1+k)/a,1));print(f'{nm}: radius {R.mean():.2f} +- {R.std():.2f}, density {np.median(rho):.3f} of the Sun, a/R {np.median(a):.1f}, longest round-orbit transit {np.median(T):.1f} ({np.percentile(T,2.5):.1f} to {np.percentile(T,97.5):.1f}) h, size of planet {np.median((.000165**.5)*R*109.1):.1f} Earths')
To=r.normal(13.5,.4,n)
for nm,e in(('planets alone at their star (half-normal 0.26)',abs(r.normal(0,.26,n))),('planets in groups (Rayleigh 0.05)',r.rayleigh(.05,n)),('flat',r.uniform(0,.9,n))):
    ok=e<.9;w=r.uniform(0,2*np.pi,n);y=1+e*np.sin(w);b=r.uniform(0,1,n);tt=T*(1-e*e)**.5/y*np.sqrt(np.clip(1-b*b,0,1));pt=np.where(ok,y/(1-e*e),0);long_=(tt>To-.8)&ok;print(f'  {nm}: share of transits this long {(pt*long_).sum()/pt.sum():.4f}; stretch in those {np.average(e[long_],weights=pt[long_]) if long_.any() else 0:.2f}')
print('least stretch for a central transit: e =',round(brentq(lambda e:np.median(T)*((1+e)/(1-e))**.5-13.5,0,.9),2),' with 13.0 h and the longest T:',round(brentq(lambda e:np.percentile(T,97.5)*((1+e)/(1-e))**.5-13.0,0,.9),2))
# round orbit: density of the star that is crossed
for b in(0,.5,.8):
    TT=13.5/24;ar=((1+.0125)**2-b*b)**.5/np.sin(np.pi*TT/P);print(f'round orbit, track {b}: density {3*np.pi*ar**3/(G*(P*86400)**2)/(Ms/(4/3*np.pi*Rs**3)):.3f} of the Sun')
for k_ in(.1,.3,.6):
    ar=(1+k_)/np.sin(np.pi*13.5/24/P);print(f'round orbit, hidden star crossed centrally by a body {k_} of its size: density {3*np.pi*ar**3/(G*(P*86400)**2)/(Ms/(4/3*np.pi*Rs**3)):.3f}; it must give at least {165e-6/k_**2*100:.2f}% of the light ({-2.5*np.log10(165e-6/k_**2):.1f} mag fainter)')
