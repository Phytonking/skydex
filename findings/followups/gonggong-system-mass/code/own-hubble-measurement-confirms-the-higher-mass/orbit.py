"""Own orbit fit: place of the moon from its state (position, velocity) at one date and the system mass; any sense, any period."""
import numpy as np,csv,pickle
from scipy.optimize import least_squares
AU=149597870.7;G=6.6743e-20;DAY=86400.;T0=58300.
geo={r['date']:{k:float(x) for k,x in r.items() if k!='date'} for r in csv.DictReader(open('geo.csv'))}
def basis(d):
    ra,de=np.radians([geo[d]['ra_deg'],geo[d]['dec_deg']]); return np.array([[-np.sin(ra),np.cos(ra),0],[-np.sin(de)*np.cos(ra),-np.sin(de)*np.sin(ra),np.cos(de)]])*(206264806.247/(geo[d]['distance_au']*AU))
def kepler(M,e):
    E=M+e*np.sin(M)
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def track(p,t):
    """p: period (d), a (1e4 km), e cos w, e sin w, pole lon, pole lat (rad), phase (rad) at T0 -> xyz in km. Angles from a node-free frame around the pole."""
    P,a,h,k,l,b,ph=p; e=min(np.hypot(h,k),.97);w=np.arctan2(k,h); z=np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)]); x=np.array([-np.sin(l),np.cos(l),0]); y=np.cross(z,x)
    E=kepler((ph-w+2*np.pi*(t-T0)/P+np.pi)%(2*np.pi)-np.pi,e); u=a*1e4*(np.cos(E)-e);v=a*1e4*np.sqrt(1-e*e)*np.sin(E); c,s=np.cos(w),np.sin(w)
    return np.outer(u*c-v*s,x)+np.outer(u*s+v*c,y)
def mass(p): return 4*np.pi**2*(p[1]*1e4)**3/(G*(p[0]*DAY)**2)/1e21
class Data:
    def __init__(s,rows): # rows: date, east, north, 2x2 covariance
        s.d=[r[0] for r in rows];s.t=np.array([geo[d]['mjd_light_left'] for d in s.d]);s.B=np.array([basis(d) for d in s.d]);s.y=np.array([r[1:3] for r in rows]);s.W=np.array([np.linalg.cholesky(np.linalg.inv(r[3])).T for r in rows])
    def res(s,p): return np.einsum('nij,nj->ni',s.W,np.einsum('nij,nj->ni',s.B,track(p,s.t))-s.y).ravel()
    def solve(s,p0): return least_squares(s.res,p0,x_scale=[1e-3,.03,.01,.01,.02,.02,.03],max_nfev=300)
def summary(r):
    V=np.linalg.inv(r.jac.T@r.jac);p=r.x;g=np.array([-2/p[0],3/p[1],0,0,0,0,0])*mass(p); e=np.hypot(p[2],p[3]); ge=np.array([0,0,p[2]/e,p[3]/e,0,0,0])
    return dict(chi2=2*r.cost,M=mass(p),eM=np.sqrt(g@V@g),P=p[0],eP=V[0,0]**.5,a=p[1]*1e4,ea=V[1,1]**.5*1e4,e=e,ee=np.sqrt(ge@V@ge),lon=np.degrees(p[4])%360,lat=np.degrees(p[5]),p=p)
def scan(D,P0=(5,60),n=4000,seed=1,top=40):
    """global search: random orbits of any period, size, shape and direction; the best are polished"""
    rng=np.random.default_rng(seed); S=[]
    for _ in range(n):
        e=.6*rng.random();w=rng.uniform(0,2*np.pi); p=np.array([1/rng.uniform(1/P0[1],1/P0[0]),rng.uniform(2,3.6),e*np.cos(w),e*np.sin(w),rng.uniform(0,2*np.pi),np.arcsin(rng.uniform(-1,1)),rng.uniform(0,2*np.pi)]); S.append((np.sum(np.arcsinh(D.res(p)/10)**2),p))
    return [p for _,p in sorted(S,key=lambda x:x[0])[:top]]
OLD=[('2009-11-06',13.0,-452.0,np.diag([16.,4.])),('2010-09-18',-219.0,127.0,np.diag([9.,36.]))]
