"""Gaia DR4 speeds of both stars of TYC 5927-537-1: inner 2.13-day orbit, with and without the 1162-day motion of the pair's centre. BTJD throughout."""
import csv,numpy as np
from sp import kep
from scipy.optimize import least_squares
OUT=dict(P=1161.731,e=.7274,T=936.875-33.168,w=np.radians(194.646),i=np.radians(155.0426),a=1.19560/1.8698)
def data():
    D=[]
    for r in csv.DictReader(open('d/rvs2.csv')):
        if r['rv_validity_flag_primary']!='true' or r['rv_validity_flag_secondary']!='true':continue
        D.append((float(r['obs_time_rv'])-1802.5,float(r['radial_velocity_primary']),float(r['radial_velocity_primary_error']),float(r['radial_velocity_secondary']),float(r['radial_velocity_secondary_error'])))
    return np.array(sorted(D)).T
def wave(t,o=OUT):return kep(t,o['P'],o['e'],o['w'],o['T'],1.)
Kpred=29.7847*OUT['a']*np.sin(OUT['i'])/(OUT['P']/365.25)/np.sqrt(1-OUT['e']**2)
def inner(t,p):return kep(t,p[0],p[1],p[2],p[3],1.)
def fit(t,A,eA,B,eB,outer=0,jit=1.,p0=None,o=OUT,Kfix=None):
    W=wave(t,o)
    def f(p,full=False):
        I=inner(t,p);KA,KB,g=p[4:7];c=g+(p[7]*W if outer else 0)+(Kfix*W if Kfix is not None else 0);mA,mB=c+KA*I,c-KB*I
        # the archive may have swapped the two stars: take the better order per visit
        sA,sB=np.hypot(eA,jit),np.hypot(eB,jit);r1=np.array([(A-mA)/sA,(B-mB)/sB]);r2=np.array([(B-mA)/sB,(A-mB)/sA]);s=(r2**2).sum(0)<(r1**2).sum(0);r=np.where(s,r2,r1);return (r,s) if full else r.ravel()
    p=np.array(p0 if p0 is not None else [2.1257890,.266,np.radians(84.5),937.799,104.6,105.6,32.3]+([0.] if outer else []),float)
    r=least_squares(f,p,x_scale=np.array([1e-5,.01,.02,.01,1,1,1]+([1] if outer else [])),loss='linear');return r,f
if __name__=='__main__':
    t,A,eA,B,eB=data();print('visits',len(t),'span',t.min(),t.max(),'predicted centre swing if third body dark: %.2f km/s'%Kpred,'wave range',wave(t).min(),wave(t).max())
    for o in(0,1):
        r,f=fit(t,A,eA,B,eB,o);e=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac)));print('outer' if o else 'inner only','chi2 %.1f for %d'%(2*r.cost,2*len(t)),np.round(r.x,5),'+-',np.round(e,5))
    R,s=f(r.x,True);I=inner(t,r.x);sA=np.where(s,B,A);sB=np.where(s,A,B)
    c=(sA*r.x[5]+sB*r.x[4])/(r.x[4]+r.x[5]);ec=np.hypot(np.where(s,eB,eA)*r.x[5],np.where(s,eA,eB)*r.x[4])/(r.x[4]+r.x[5])
    for q in zip(t,np.round(sA,1),np.round(sB,1),np.round(c,1),np.round(ec,1),np.round(wave(t),2),np.round(R[0],1),np.round(R[1],1)):print(*q)
