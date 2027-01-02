"""Gaia DR4 speeds of AN Pup: inner orbit (circle, known clock) with and without the outer orbit found from positions and eclipse times."""
import csv,numpy as np
from joint import *
x=np.load('best.npy');c,zt,rt=J.chi(x,full=True)
R=[r for r in csv.DictReader(open('d/an/single.csv')) if r['rv_validity_flag']=='true'];t=np.array([float(r['obs_time_rv']) for r in R])-1802.5;v=np.array([float(r['radial_velocity']) for r in R]);e=np.array([float(r['radial_velocity_error']) for r in R])
from both import T0,PB
def dl(t):a,b=kepl(2*np.pi*(t-x[2])/x[0],x[1]);return zt[3]*a+zt[4]*b
vo=(dl(t+.5)-dl(t-.5))*60*299792.458/86400
ph=2*np.pi*(t-T0-(zt[0]+zt[1]*(t-3500)/1000+dl(t))/1440)/PB
def fit(A,n):
    w=1/np.hypot(e,n);z=np.linalg.lstsq(A*w[:,None],v*w,rcond=None)[0];C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]));r=(v-A@z)*w;return z,C.diagonal()**.5,(r**2).sum(),(r**2).sum()+2*np.log(np.hypot(e,n)).sum()
o=np.ones(len(t));M=[('no orbit',np.c_[o]),('inner',np.c_[o,np.sin(ph),np.cos(ph)]),('inner+outer',np.c_[o,np.sin(ph),np.cos(ph),vo]),('inner+outer, size as expected',None)]
print('speeds',len(v),'scatter %.1f typical error %.1f; expected outer speeds %.1f to %.1f km/s over the orbit'%(v.std(),np.median(e),*(lambda q:(q.min(),q.max()))(np.array([(dl(s+.5)-dl(s-.5))*60*299792.458/86400 for s in np.linspace(0,x[0],200)]))))
for n,A in M[:3]:
    b=min(np.arange(0,25,.5),key=lambda s:fit(A,s)[3]);z,s,ch,l=fit(A,b);print('%-12s chi2(own errors) %.1f'%(n,fit(A,0)[2]),'extra %.1f -2lnL %.1f'%(b,l),'values',np.round(z,2),'+-',np.round(s,2))
g=np.random.default_rng(0);A=M[2][1];k=fit(A,5)[0][3];print('outer part in units of the expected one %.2f; same after shuffling the dates of the outer part: spread %.2f'%(k,np.std([fit(np.c_[A[:,:3],g.permutation(vo)],5)[0][3] for _ in range(2000)])))
