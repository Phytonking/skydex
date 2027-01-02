"""Gaia DR4 brightness of AN Pup in eclipse, 2014-2020: an independent look at the delays. Model: mean TESS eclipse, stretched in depth, moved by q times the delay expected from the joint orbit."""
import csv,numpy as np,pickle
from scipy.optimize import minimize
from joint import *
from both import T0,PB
from lcs import raw
x=np.load('best.npy');c,zt,rt=J.chi(x,full=True)
def dl(t):a,b=kepl(2*np.pi*(t-x[2])/x[0],x[1]);return zt[3]*a+zt[4]*b
R=[r for r in csv.DictReader(open('d/an/phot.csv'))]
# folded TESS curve, sectors 7 and 34 (nearest in time), clock with the outer orbit
X=[];Y=[]
for s in(7,34):
    t,f=raw('an',s,2.);p=((t-T0-(zt[0]+zt[1]*(t-3500)/1000+dl(t))/1440)/PB)%1;X.append(p);Y.append(f/np.percentile(f,90))
X,Y=np.concatenate(X),np.concatenate(Y);g=np.linspace(0,1,201);m=np.array([np.median(Y[abs((X-a+.5)%1-.5)<.006]) for a in g])
for band,tk,mk,sg in(('G','g_obs_time','g_mag',.004),('BP','bp_obs_time','bp_mag',.006),('RP','rp_obs_time','rp_mag',.006)):
    q=[(float(r[tk]),float(r[mk])) for r in R if r[tk] not in('','null','NaN') and r[mk] not in('','null','NaN')];t,y=np.array(q).T;t=t-1802.5;k=np.isfinite(t)&np.isfinite(y);t,y=t[k],y[k]
    def mod(p):
        """zero shift, rate, size of the delay"""
        ph=((t-T0-(zt[0]+p[0]+zt[1]*(t-3500)/1000+p[1]*(t-950)/1000+p[2]*dl(t))/1440)/PB)%1;M=-2.5*np.log10(np.interp(ph,g,m));se=np.where(abs(ph-.5)<.11,M,0);M=M-se;return np.c_[np.ones(len(t)),M,se,np.cos(4*np.pi*ph),(t-950)/1000,np.cos(2*np.pi*ph)]
    def chi(p,full=False):
        A=mod(p);ok=np.ones(len(t),bool)
        z=np.linalg.lstsq(A,y,rcond=None)[0]
        for _ in range(5):r=y-A@z;s=1.48*np.median(abs(r));w=1/np.maximum(1,abs(r)/(2*s));z=np.linalg.lstsq(A*w[:,None]**.5,y*w**.5,rcond=None)[0]
        r=y-A@z;u=np.minimum(abs(r)/.006,4);return (u**2).sum() if not full else (z,r)
    def best(fixed=None):
        o=None
        for a in(-4,0,4):
            for b in((fixed,) if fixed is not None else(0.,1.,2.)):
                f=(lambda p:chi((p[0],p[1],fixed))) if fixed is not None else chi
                r=minimize(f,[a,0] if fixed is not None else [a,0,b],method='Nelder-Mead',options=dict(maxiter=600));
                if o is None or r.fun<o.fun:o=r
        return o
    b=best();z,r=chi(b.x,True);sc=max(1,b.fun/(len(t)-9));L=[(q,(best(q).fun-b.fun)/sc) for q in(-1.,0.,.5,1.,1.5,2.)];print(band,len(t),'best size %.2f'%b.x[2],'misfit %.1f scatter %.4f'%(b.fun,1.48*np.median(abs(r))),'depth factors',np.round(z[1:3],2),'| chi2 above best, by size:',' '.join('%.1f:%.1f'%v for v in L))
