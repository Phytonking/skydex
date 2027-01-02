"""Masses, sizes, third star and the fastest tipping it can cause."""
import numpy as np
P=4.942122;si=np.sin(np.radians(84.89));PY=565.965/365.25
def roche(q):a=q**(2/3);b=q**(1/3);return .49*a/(.6*a+np.log(1+b))
def third(M,a=.34158/.60071):
    m=1.
    for _ in range(200):m=(a**3/PY**2*(M+m)**2)**(1/3)
    return m
for n,K1,K2 in(('spectra outside eclipses',42,219),('all spectra',59,216),('low',39,206),('high',67,227),('Gaia mass ratio 0.196',.1956*218,218)):
    M=1.03615e-7*P*(K1+K2)**3/si**3;m1=M*K2/(K1+K2);m2=M-m1;a=4.208*P**(2/3)*M**(1/3);R2=roche(m2/m1)*a;R1=.4621*a-R2;m3=third(M)
    a1=(M*(P/365.25)**2)**(1/3);a2=((M+m3)*PY**2)**(1/3);G1=m1*m2/M*np.sqrt(M*a1);G2=M*m3/(M+m3)*np.sqrt((M+m3)*a2*(1-.2414**2))
    r=.75*360/PY*(P/565.965)*m3/(M+m3)*(1-.2414**2)**-1.5;d=[r*abs(np.cos(j)*np.sin(j))*np.sqrt(G1**2+G2**2+2*G1*G2*np.cos(j))/G2 for j in np.radians([17.3,30,45])]
    dyn=15/(16*np.pi)*m3/(M+m3)*P**2/565.965*(1-.2414**2)**-1.5*1440
    print('%s: K1 %.0f K2 %.0f masses %.1f + %.1f = %.1f suns; distance %.1f solar radii, cool star if filling its space %.1f, hot star %.1f; third star %.1f suns if dark; fastest tipping %.2f / %.2f / %.2f deg per year at 17 / 30 / 45 degrees between the orbits; scale of the pull on the eclipse times %.1f min'%(n,K1,K2,m1,m2,M,a,R2,R1,m3,*d,dyn))
