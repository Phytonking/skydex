"""Tilt of the close orbit from TESS alone (the entry used ZTF and Gaia): two limb-darkened discs, light of both stars and a third free in every sector."""
import pickle,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from lc import P,T0
LC=pickle.load(open('lc.pkl','rb'));NR=30
def cover(z,rs,ro,u):
    e=np.linspace(0,1,NR+1);r=rs*np.sin((e[1:]+e[:-1])/2*np.pi/2);A=np.diff((rs*np.sin(e*np.pi/2))**2);w=A*(1-u+u*np.sqrt(1-(r/rs)**2));w/=w.sum();z=np.maximum(z,1e-9)[:,None];return (np.arccos(np.clip((z*z+r*r-ro*ro)/(2*z*r),-1,1))/np.pi)@w
D=[]
for s in(44,45,59,71,72):
    _,_,t,ph,y,sd,dt,T=[x for x in LC if x[0]==s and x[1]==0][0];x=(ph+.25)%1-.25;n=480;b=((x+.25)*n).astype(int);c=np.bincount(b,minlength=n);ok=c>1;Y=np.bincount(b,y,n)[ok]/c[ok];X=np.bincount(b,x,n)[ok]/c[ok];k=(abs(X)<.09)|(abs(X-.5)<.09);e=sd/np.sqrt(c[ok]);D.append((s,X[k],Y[k],np.maximum(e,np.median(e))[k],dt))
def res(p,inc,full=False):
    r1,k=p[:2];ci=np.cos(np.radians(inc));o=[]
    for (s,x,y,e,dt),ze in zip(D,p[2:]):
        h1=h2=0;m=5
        for q in(np.arange(m)+.5)/m-.5:
            a=2*np.pi*(x+q*max(dt/P,1/480)-ze/100);z=np.sqrt(np.sin(a)**2+(np.cos(a)*ci)**2);f=np.cos(a)>0;h1=h1+np.where(f,cover(z,r1,r1*k,.3),0)/m;h2=h2+np.where(f,0,cover(z,r1*k,r1,.45))/m
        near=abs(x)<.2;A=np.c_[near*1.,~near*1.,near*(x),(~near)*(x-.5),-h1,-h2]/e[:,None];c=np.linalg.lstsq(A,y/e,rcond=None)[0]
        if c[5]<0:A=A[:,:5];c=np.linalg.lstsq(A,y/e,rcond=None)[0]
        o.append(y/e-A@c)
    return np.concatenate(o)
def one(a):
    i,ks=a;o=None
    for r0,k0 in((.18,.45),(.2,.7),(.15,1.),(.13,1.4)):
        if not ks[0]<k0<ks[1]:k0=np.clip(k0,ks[0]+.02,ks[1]-.02)
        r=least_squares(res,[r0,k0]+[0.]*len(D),args=(i,),bounds=([.05,ks[0]]+[-2]*len(D),[.4,ks[1]]+[2]*len(D)),x_scale=[.02,.05]+[.1]*len(D),diff_step=1e-4)
        if o is None or r.cost<o.cost:o=r
    return i,ks,2*o.cost,o.x[:2]
if __name__=='__main__':
    I=(90,88,86,85,84,82,80,78,76)
    with Pool(8) as p:R=p.map(one,[(i,k) for k in((.1,1.),(1.,2.)) for i in I],1)
    n=sum(len(d[1]) for d in D);b=min(r[2] for r in R);sc=b/(n-37);print('points',n,'best chi2 %.0f'%b)
    for r in R:print('companion %s: tilt %d scaled misfit above best %.1f, star radius %.3f, size ratio %.2f'%('smaller' if r[1][1]==1. else 'larger',r[0],(r[2]-b)/sc,*r[3]))
