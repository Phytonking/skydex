"""Masses, sizes and what a third star would have to do. K from twin.py; sizes and tilt from tilt.py."""
import numpy as np
P=3.693602;K1,K2=104.0,121.2;i=np.radians(85.);f=1.03615e-7*P*(K1+K2)**2/np.sin(i)**3;m1,m2=f*K2,f*K1;M=m1+m2
a=P*86400*(K1+K2)*1e5/2/np.pi/np.sin(i)/6.957e10;print('masses %.2f %.2f, distance of the stars %.1f Rsun, sizes %.2f %.2f Rsun'%(m1,m2,a,.115*a,.117*a))
for Po,w in((94.2,1.10),(190.1,1.58)):
    kb=2*np.pi*w*60*299792.458/(Po*86400);fm=1.03615e-7*Po*kb**3;m3=np.linspace(.01,6,60000);ml=m3[np.argmin(abs(m3**3/(M+m3)**2-fm))]
    print('\nperiod',Po,'wobble',w,'min: as light travel swing %.1f km/s, third star at least %.2f Msun'%(kb,ml))
    for m in(.1,.2,.3,.5,1.,2.):
        node=4/3*Po**2/P*(M+m)/m/365.25;A=P**2/Po*1440*m/(M+m)/2/np.pi;k=213*(m/1)*((M+m))**(-2/3)*(Po/365.25)**(-1/3)*.14  # km/s: 29.8*m/(M+m)^(2/3)/P^(1/3)
        k=29.785*m*(M+m)**(-2/3)*(Po/365.25)**(-1/3);print('  third star %.1f: swing of pair up to %.1f km/s, full turn of the tilt about %.0f yr (x1/cos tilt), needed tilt between orbits about %.0f deg for 0.43 deg/yr, size of pull delays up to ~%.1f min'%(m,k,node,np.degrees(np.arcsin(min(1,.43/(360/node)))) ,A))
