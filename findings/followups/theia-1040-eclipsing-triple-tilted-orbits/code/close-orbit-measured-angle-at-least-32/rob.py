"""3-sigma lower limit on the tilt of the close orbit: single sectors, simple aperture, other darkening at the edge, and planted eclipses of known tilt."""
import close,pickle,numpy as np
from close import *
from multiprocessing import Pool
IS=np.array([85,83,81,80,79,78,77,76,75,74,72,70,67.]);KS=(.45,.55,.65,.8,1.,1.25,1.7)
def build(rad,ss):
    o=[]
    for s in ss:
        _,_,t,ph,y,sd,dt,T=[x for x in LC if x[0]==s and x[1]==rad][0];x=(ph+.25)%1-.25;n=480;b=((x+.25)*n).astype(int);c=np.bincount(b,minlength=n);ok=c>1;Y=np.bincount(b,y,n)[ok]/c[ok];X=np.bincount(b,x,n)[ok]/c[ok];k=(abs(X)<.09)|(abs(X-.5)<.09);e=sd/np.sqrt(c[ok]);o.append((s,X[k],Y[k],np.maximum(e,np.median(e))[k],dt))
    return o
ZP={19:-.094,59:-.159,73:-.182,86:-.198}
def setu(u1,u2):
    c0=cover0
    close.cover=lambda z,a,b,u:c0(z,a,b,{.3:u1,.45:u2}[u])
cover0=close.cover
def prof(D_,u=(.3,.45)):
    setu(*u);close.D=D_;z=[ZP[d[0]] for d in D_];out=[]
    for i in IS:
        best=1e9
        for k in KS:
            need=np.sqrt(np.sin(2*np.pi*.0355)**2+np.cos(np.radians(i))**2);g=need/(1+k)*np.array([.9,.95,1.,1.05,1.1,1.18]);c=[(lambda r:r@r)(close.res(np.r_[r1,k,z],i)) for r1 in g];j=int(np.argmin(c));best=min(best,c[j])
            if 0<j<5:
                q=np.polyfit(g[j-1:j+2],c[j-1:j+2],2);r1=-q[1]/2/q[0];best=min(best,(lambda r:r@r)(close.res(np.r_[r1,k,z],i)))
        out.append(best)
    c=np.array(out);n=sum(len(d[1]) for d in D_);d=(c-c.min())/(c.min()/(n-8*len(D_)));j=d.argmin();lim=np.interp(9,d[j:],IS[j:]) if d[j:].max()>9 else 0;return IS[j],lim,c.min()/n
def model(D_,i,r1,k):
    """best curve of a known geometry, for planting"""
    setu(.3,.45);close.D=D_;z=[ZP[d[0]] for d in D_];r=close.res(np.r_[r1,k,z],i);o=[];a=0
    for d in D_:n=len(d[1]);o.append(d[2]-r[a:a+n]*d[3]);a+=n
    return o,r
def job(a):
    nm,rad,ss,u,pl=a;D_=build(rad,ss)
    if pl:
        i,r1,k,seed=pl;rng=np.random.default_rng(seed);m,_=model(D_,i,r1,k);_,rr=model(D_,81,.111,1.25);a0=0;N=[]
        for d,y in zip(D_,m):n=len(y);e=np.roll(rr[a0:a0+n],rng.integers(n))*rng.choice([-1,1]);a0+=n;N.append((d[0],d[1],y+e*d[3],d[3],d[4]))
        D_=N
    return nm,prof(D_,u)
if __name__=='__main__':
    A=(19,59,73,86);J=[('all sectors',0,A,(.3,.45),None)]+[('sector %d'%s,0,(s,),(.3,.45),None) for s in A]+[('simple aperture',1.8,A,(.3,.45),None),('darkening 0.15, 0.30',0,A,(.15,.3),None),('darkening 0.50, 0.60',0,A,(.5,.6),None)]
    J+=[('planted %d'%i,0,A,(.3,.45),(i,r,k,s)) for i,r,k in((74,.16,1.),(70,.204,.9),(81,.111,1.25),(83,.15,.55)) for s in range(6)]
    with Pool(8) as p:
        R=p.map(job,J,1)
    for nm,r in R[:8]:print('%-22s best %d, 3-sigma lowest tilt %.1f, misfit per point %.2f'%(nm,*r))
    for i in(70,74,81,83):q=[r for nm,r in R if nm=='planted %d'%i];print('planted tilt',i,'| best found',[int(r[0]) for r in q],'| lowest tilt allowed',[round(float(r[1]),1) for r in q])
