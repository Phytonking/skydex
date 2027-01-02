"""TIC 272384235: the single eclipse as the companion passing behind the star; and forecasts."""
import numpy as np
from scipy.optimize import least_squares
import chance as c
from rv import rv,conj
t,v,s=c.t,c.v,c.s;out=[]
for lab,sec in(('in front',False),('behind',True)):
    b=None
    for P in np.arange(31.85,32.07,.02):
        for e,w in((.3,-.7),(.3,0),(.3,-1.5),(.1,0)):
            def g(p):
                x=conj(p,sec);return np.r_[(rv(p,t)-v)/s,max(0,np.hypot(p[2],p[3])-.9)*1e3,max(0,-p[4])*1e3,(x-c.TE-p[0]*np.round((x-c.TE)/p[0]))/.01]
            r=least_squares(g,[P,1793,e*np.cos(w),e*np.sin(w),15,-17],x_scale=[.01,1,.1,.1,1,1],max_nfev=200);b=r if b is None or r.cost<b.cost else b
    p=b.x;K,e=p[4],np.hypot(p[2],p[3]);print('companion %s: misfit %.1f, P %.4f +- %.4f, K %.1f, ovalness %.2f'%(lab,2*b.cost,p[0],np.linalg.inv(b.jac.T@b.jac)[0,0]**.5,K,e))
from astropy.time import Time
for P in(31.9110,31.9145,31.9210,31.9295):print('period',P,[Time(2457000+3779.2007+n*P,format='jd').iso[:13] for n in(23,24,25)])
