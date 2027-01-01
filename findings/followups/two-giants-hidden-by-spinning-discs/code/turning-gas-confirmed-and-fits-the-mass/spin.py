"""Rival idea: the dark body covers one side of a turning star, which also moves the lines first away and then towards us. Two checks: how fast does the star turn, and are the lines in eclipse only moved, or deeper?"""
import numpy as np,load as L,orb as O,gas as G
from scipy.optimize import least_squares
for s in 'AB':
    t,x,v,A,S=G.setup(s); o=np.abs(x)>O.HALF[s]+3; w=1/S[o]**2; T=(A[o]*w).sum(0)/w.sum(0); m=(L.W>8677)&(L.W<8693); c=np.linspace(-1,1,m.sum()); LN=G.LN['N']
    f=lambda p:(p[0]+p[1]*c-sum(a*np.exp(-.5*(((L.W/l-1)*L.C-p[2])/p[3])**2) for (l,_),a in zip(LN,p[4:]))[m]-T[m]); r=least_squares(f,[1,0,10 if s=='A' else 70,20,.1,.1,.1],x_scale=[.1,.1,10,10,.1,.1,.1]); sg=r.x[3]; fw=2.355*abs(sg); print(s,'nitrogen lines of the star: full width %.0f km/s (the instrument alone: 26); so the star turns at no more than about %.0f km/s'%(fw,np.sqrt(max(fw**2-26**2,0))/1.6))
    print('   turning once per orbit, a star of 75 / 57 Suns would show %.0f km/s'%(2*np.pi*(75 if s=='A' else 57)*695700/(O.PER[s]*86400)))
    for nm,k in (('before the middle',(x<-5)&(x>-40)),('after the middle',(x>5)&(x<40))):
        w=1/S[k]**2; D=(A[k]*w).sum(0)/w.sum(0); cont=lambda y:np.median(y[(L.W>8612)&(L.W<8628)]); n=lambda y,a,b:np.sum((1-y/cont(y))[(L.W>a)&(L.W<b)])*.25; print('   %s: nitrogen absorbs %.2f A (outside eclipse %.2f), hydrogen 14 %.2f A (outside %.2f)'%(nm,n(D,8680,8692),n(T,8680,8692),n(D,8590,8611),n(T,8590,8611)))
