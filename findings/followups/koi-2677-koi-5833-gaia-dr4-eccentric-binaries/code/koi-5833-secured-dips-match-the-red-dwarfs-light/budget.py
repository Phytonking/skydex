"""How much of the Kepler light can the red dwarf give? Mass from orbit -> infrared brightness (Mann et al. 2019 / Mamajek table) -> Kepler band with real spectra (Pickles)."""
import numpy as np
from astropy.io import fits
R=np.loadtxt('kresp.dat');T=np.load('sign2677.npz')
def band(w,f,lo,hi):m=(w>lo)&(w<hi);return np.trapezoid(f[m]*w[m],w[m])/np.trapezoid(w[m],w[m])
SP={23:'F8/G0',26:'G2',27:'G5',38:'M0',39:'M1',40:'M2',41:'M2.5',42:'M3',43:'M4',44:'M5'}
vega={'V':3.63e-9,'K':4.283e-11};S={}
for i in SP:
    d=fits.getdata('d/pk/%d.fits'%i);w,f=np.array(d['WAVELENGTH'],float),np.array(d['FLUX'],float);r=np.interp(w/10,R[:,0],R[:,1],0,0);kep=np.trapezoid(f*w*r,w)
    V=band(w,f,5050,6000);K=band(w,f,20000,23100);kd=-2.5*np.log10(kep)
    S[i]=(-2.5*np.log10(V/vega['V'])+2.5*np.log10(K/vega['K']),kd+2.5*np.log10(K/vega['K']));print(i,SP[i],'V-Ks %.2f'%S[i][0],'Kepler-Ks (own zero) %.2f'%(S[i][1]-0))
B=[-0.642,-0.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4];g=np.linspace(4.5,10.5,2000);mm=10**sum(b*(g-7.5)**i for i,b in enumerate(B));MK=lambda m:np.interp(m,mm[::-1],g[::-1])
SpV=np.array([(.50,4.00),(.44,4.23),(.40,4.43),(.37,4.60),(.27,5.00),(.23,5.25),(.184,5.65),(.162,5.95)])[::-1]      # Mamajek table: mass, V-Ks
late=np.array(sorted(S[i] for i in(38,39,40,41,42,43,44)));star=np.interp(1.40,[S[23][0],S[26][0]],[S[23][1],S[26][1]]);rng=np.random.default_rng(1)
for n,K,see in(('2677',12.137,1662),('5833',11.667,747)):
    z=np.load('joint%s.npz'%n);M=z['m2'] if n=='5833' else np.r_[z['mk']];N=len(M);ms=K-10+5*np.log10(z['plx']);md=MK(M)+rng.normal(0,.05,N)
    dK=md-ms;q=100*10**(-.4*dK);vk=np.interp(M,SpV[:,0],SpV[:,1])+rng.normal(0,.2,N);kp=np.interp(vk,late[:,0],late[:,1])-star;r=1e6*10**(-.4*(dK+kp));p=lambda x:'%.3g (%.3g-%.3g)'%tuple(np.percentile(x,[50,16,84]))
    print(n,'mass',p(M),'red dwarf M_Ks',p(md),'star M_Ks %.2f'%np.median(ms),'| light in Ks %%: %s'%p(q),'| light in Kepler ppm: %s, lost at the dip %d'%(p(r),see),'| mass the dip alone asks for: %s'%p(M*0+np.interp(-see,-np.array([np.median(1e6*10**(-.4*(MK(m)-ms+np.interp(np.interp(m,SpV[:,0],SpV[:,1]),late[:,0],late[:,1])-star))) for m in np.linspace(.45,.1,60)]),np.linspace(.45,.1,60))))
