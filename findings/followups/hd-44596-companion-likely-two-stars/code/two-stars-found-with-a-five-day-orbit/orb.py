"""Pulse orbit from the entry's 120 delays: free, and with the eccentricity held."""
import csv,sys;sys.path.insert(0,'entry')
import numpy as np,math
from scipy.optimize import least_squares
from orbit_tools import anomaly
d=np.array([[float(x) for x in r] for r in list(csv.reader(open('entry/pulse_delays.csv')))[1:]]).T;t=d[0]-2457936;y,s=d[1:]
def orb(p):X,Y,_=anomaly(t,p[0],p[1],p[3]);return p[4]*(X*math.sin(p[2])+Y*math.cos(p[2]))
def f(p):r=(y-orb(p))/s;A=np.c_[np.ones(len(t)),t/1000]/s[:,None];return r-A@np.linalg.lstsq(A,r,rcond=None)[0]
for e in(None,.45,.55,.58):
    r=min((least_squares(lambda p:np.r_[f(p),0 if e is None else (p[1]-e)/.001],[200.4,.5,w,T,260],x_scale=[1,.1,.2,5,20],bounds=([195,0,-8,500,50],[206,.9,10,640,600])) for w in(0,2,4) for T in(520,560,600)),key=lambda r:r.cost);p=r.x;print('P %.2f e %.3f w %.1f T %.1f (T-3P %.1f) a sin i %.1f s chi2 %.1f K %.1f km/s'%(p[0],p[1],np.degrees(p[2])%360,p[3],p[3]-3*p[0],p[4],2*r.cost,2*np.pi*p[4]*299792.458/(p[0]*86400)/np.sqrt(1-p[1]**2)))
