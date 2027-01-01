"""KOI-2677 with APOGEE, and both stars' orbits, masses and distances between the stars at the two conjunctions."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from sign import *
AU=149597870.7;RS=695700.
def setup(n):
    s=Star(n);z=np.load('sign%s.npz'%n);s.q0=z['q'];s.JA=float(z['JA']);s.ap=None
    if n=='2677':A=np.array([(float(r['jd']),float(r['vhelio_kms']),np.hypot(float(r['vrelerr_kms']),.08)) for r in csv.DictReader(open('entry/apogee_dr17_koi2677_visits.csv'))]);s.ap=A
    return s
def res(s,q,use='ag',sg=1,jv=.0):      # q: h,k,O,ci,a,K; dark companion is NOT assumed here
    o=[s.ra(q)]
    if s.ap is not None and 'a' in use:
        A=s.ap;W=1/A[:,2];B=np.c_[np.ones(len(A))]*W[:,None];z=(A[:,1]-sg*q[5]*s.shape(q,yr(A[:,0])))*W;o.append(z-B@np.linalg.lstsq(B,z,rcond=None)[0])
    if 'g' in use:
        V=s.V;W=1/V[:,2];z=(V[:,1]-sg*q[5]*s.shape(q,yr(V[:,0])))*W;B=W[:,None];o.append(z-B@np.linalg.lstsq(B,z,rcond=None)[0])
    return np.concatenate(o)
def fit(s,use='ag',sg=1):
    b=None
    for f in(s.q0,np.r_[-s.q0[0],s.q0[1],s.q0[2:]],np.r_[s.q0[0],-s.q0[1],s.q0[2:]]):
        r=least_squares(lambda q:res(s,q,use,sg),np.r_[f,8.],x_scale=[.05,.05,.1,.05,.05,1],bounds=([-.67,-.67,-20,-1,0,0],[.67,.67,20,1,2,60]))
        if b is None or r.cost<b.cost:b=r
    return b
def mass(aau,P,M1):                     # dark companion: light = the star
    x=.3
    for _ in range(60):x=aau/(P*P*(M1+x))**(1/3)*(M1+x)
    return x
M1={'2677':(1.15,.09),'5833':(1.07,.09)}
if __name__=='__main__':
    for n in S:
        s=setup(n);rng=np.random.default_rng(3)
        for sg in(1,-1):
            r=fit(s,sg=sg);print(n,'star in front' if sg>0 else 'companion in front','chi2 %.1f'%(2*r.cost),'parts',[round(x,1) for x in(lambda v:[(v[:len(s.d['y'])]**2).sum(),(v[len(s.d['y']):]**2).sum()])(res(s,r.x,sg=sg))],'K %.2f'%r.x[5])
            if sg>0:b=r
        q=b.x;s.ra(q);C=np.linalg.inv(b.jac.T@b.jac);print('   best h,k,node,cosi,a,K',q.round(3),'+-',np.sqrt(np.diag(C)).round(3),'e %.3f'%np.hypot(*q[:2]),'plx %.3f'%s.plx)
        Q=rng.multivariate_normal(q,C,4000);Q=Q[np.hypot(Q[:,0],Q[:,1])<.85];m1=rng.normal(*M1[n],len(Q));pl=s.plx+rng.normal(.03,.015,len(Q))
        m2=np.array([mass(x[4]/p,s.P,m) for x,p,m in zip(Q,pl,m1)]);a=(s.P**2*(m1+m2))**(1/3)*AU;h,k=Q[:,0],Q[:,1];e2=1-h*h-k*k
        f=Q[:,5]*np.sqrt(e2)*s.P*365.25*86400/(2*np.pi)/a   # a1 sin i/a = m2/(m1+m2)
        mk=f*m1/(1-f);Kx=2*np.pi*(Q[:,4]/pl)*4.74047/s.P/np.sqrt(e2)
        # distance at dip: r=a(1-e^2)/(1+e cos nu), nu=270-w -> 1-k ; other side 1+k ; sideways speed = 2pi a/P (1-+k)/sqrt(1-e2)
        rd,ro=a*e2/(1-k),a*e2/(1+k);vd=2*np.pi*a/(s.P*365.25*86400)*(1-k)/np.sqrt(e2);vo=2*np.pi*a/(s.P*365.25*86400)*(1+k)/np.sqrt(e2)
        p=lambda x,u=1:'%.3f (%.3f-%.3f)'%tuple(np.percentile(x,[50,16,84])*u)
        print('   e',p(np.sqrt(1-e2)),'M2 from positions (dark)',p(m2),'M2 from speeds',p(mk),'K expected from positions',p(Kx));print('   gap at dip [AU]',p(rd/AU),'other side',p(ro/AU),'sideways speed km/s',p(vd),'other side',p(vo))
        np.savez('joint%s.npz'%n,Q=Q,m1=m1,m2=m2,mk=mk,a=a,rd=rd,ro=ro,vd=vd,vo=vo,q=q,plx=pl)
        # time of the other meeting
        h,k=q[:2];w=np.arctan2(k,h);e=np.hypot(h,k);t=np.linspace(0,1,200001);v=[]
        for x in Q[:300]:
            e_=np.hypot(x[0],x[1]);w_=np.arctan2(x[1],x[0]);nu=.5*np.pi-w_;E=2*np.arctan2(np.sqrt(1-e_)*np.sin(nu/2),np.sqrt(1+e_)*np.cos(nu/2));v.append((((E-e_*np.sin(E))/2/np.pi+(s.tp(e_,w_)-s.td)/s.P)%1)*s.P0)
        print('   other meeting, days after the dip',p(np.array(v)))
