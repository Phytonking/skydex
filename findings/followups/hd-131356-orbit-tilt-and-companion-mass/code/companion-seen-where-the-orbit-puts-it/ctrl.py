"""Controls: pulsation period in Gaia's light; direction of the companion from parts of the data and for other nights; planted orbits."""
import csv,numpy as np
from orb import *
from test import PP,JP,MID,ang
z=np.load('orb.npz');q0,JA=z['q'],float(z['JA']);ia,iv=np.arange(NA),np.arange(NV)
P=[(float(r['g_obs_time'])-1802.5,float(r['g_mag'])) for r in csv.DictReader(open('d/EPOCH_PHOTOMETRY')) if r['g_mag'] and r['g_obs_time']];t,m=np.array(P).T;print('light: points',len(t),'scatter %.3f mag'%m.std());b=[]
for p in np.linspace(20,120,6000):
    u=2*np.pi*t/p;A=np.array([1+0*u,np.cos(u),np.sin(u),t-t.mean()]).T;c=np.linalg.lstsq(A,m,rcond=None)[0];b.append((((m-A@c)**2).sum(),p,np.hypot(c[1],c[2])))
b0=((m-np.polyval(np.polyfit(t,m,1),t))**2).sum();print('best pulsation periods (d), part of the scatter explained:',[(round(x[1],2),round(1-x[0]/b0,2),round(x[2],3)) for x in sorted(b)[:1]+sorted(x for x in b if abs(x[1]-min(b)[1])>3)[:2]])
def dirn(q,mjd=MID):x,y,_=sky(q,yr(mjd));return np.degrees(np.arctan2(-x,-y))%360,np.hypot(x,y)
def sh(n,q):print('%-34s tilt %.1f node %.1f e %.2f -> companion at %.1f deg, star %.2f mas out'%(n,np.degrees(np.arccos(q[5])),np.degrees(q[4])%360,q[1],*dirn(q)))
for n,u,i in(('all','avo',ia),('odd positions','avo',ia[::2]),('even positions','avo',ia[1::2]),('first 60%','avo',ia[:int(.6*NA)]),('last 60%','avo',ia[int(.4*NA):]),('positions only','a',ia),('positions + Gaia speeds','av',ia),('positions + published orbit','ao',ia)):sh(n,best(u,[q0],i,iv,JA,JP,PP)[1])
q=best('avo',[q0],ia,iv,JA,JP,PP)[1]
for mj in(59254,58917):print('if the nights were around MJD',mj,'companion at %.1f deg, star %.2f mas out'%dirn(q,mj))
# light moving with the companion instead: the star would be seen on the other side
r=np.random.default_rng(2);y0=d['y'].copy();x,y,_=sky(q,d['t']);A=np.array([np.sin(d['psi']),np.cos(d['psi'])]);o=[]
for k in range(40):d['y'][:]=A[0]*x+A[1]*y+.34*d['f']+r.normal(size=NA)*np.hypot(d['s'],JA);w=best('a',[q0],ia,iv,JA,JP)[1];o.append((np.degrees(np.arccos(w[5])),np.degrees(w[4])%360,*dirn(w)))
o=np.array(o);d['y'][:]=y0;print('planted tilt %.1f node %.1f direction %.1f star %.2f; found'%(np.degrees(np.arccos(q[5])),np.degrees(q[4])%360,*dirn(q)),np.round(o.mean(0),2),'+-',np.round(o.std(0),2))
n=100000;c=r.uniform(-1,1,n);an=r.uniform(0,360,n);print('random disc within 8 / 14 deg of the orbit: %.4f %.4f'%tuple(np.mean(ang(135.3,32.3,np.degrees(np.arccos(c)),an)<k) for k in(7.7,14.35)))
