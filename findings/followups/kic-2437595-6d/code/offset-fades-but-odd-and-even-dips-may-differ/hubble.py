"""Hubble test in numbers: light after the dip minus light in the dip, aperture of 8 pixels, with every exposure and with one left out."""
import numpy as np,dip;from dip import *;phot_F=np.load('d/phot.npz')['F']
Q=np.loadtxt('d/mid.txt');TM=dict(ln=(53564.56505,53564.57895),lp=(53564.58074,53564.59465),m0=(53564.62871,53564.64335),m2=(53564.64514,53564.65978),m6=(53564.69532,53564.70996),m8=(53564.71175,53564.72639))
from astropy.time import Time;from astropy.coordinates import SkyCoord,EarthLocation;import astropy.units as u
mid=np.loadtxt('d/midbest.txt');E=list(TM);h=[]
for e in E:
    t0=Time(np.mean(TM[e]),format='mjd',scale='utc',location=EarthLocation.from_geocentric(0,0,0,unit='m'));b=(t0.tdb+t0.light_travel_time(SkyCoord(290.236554*u.deg,37.768381*u.deg))).jd;h.append((b-mid)*24)
h=np.array(h);print('exposure middles, hours from the predicted mid-dip:',dict(zip(E,np.round(h,2))))
s=(h[None]-(Q[:,None]-mid)*24);ins=abs(s)<1.5;print('chance that each lies inside the dip (within 1.5 h):',np.round(ins.mean(0),2))
for nm,i in(('KIC 2437595',t),('cluster member',m)):
    for out in(None,0,1,2,3,4,5):
        w=np.array([-1.]*4+[1.]*2)
        if out is not None:w[out]=0
        w[:4]/=abs(w[:4].sum());w[4:]/=w[4:].sum();W=w;v,sc,c,me,sd,n,g=run(2,i,.6);d=me@w;cc=((np.log(phot_F[:,2])-np.log(phot_F[:,2]).mean(1)[:,None]));
        k=(abs(G[:,2]-G[i,2])<.6)&(chip==chip[i]);k[[t,m]]=False;x=cc[k]@w;x=x-np.median(x);s1=1.48*np.median(abs(x));print('  %-15s %-14s after minus in %+.2f%% +- %.2f%%  (%d stars; %.0f%% of them higher)'%(nm,'all six' if out is None else 'without '+E[out],100*d,100*s1,k.sum(),100*(x>d).mean()))
