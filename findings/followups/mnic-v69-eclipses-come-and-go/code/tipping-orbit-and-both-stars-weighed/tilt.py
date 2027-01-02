"""Two stars as limb-darkened discs. Each sector may differ in the tilt of the orbit, or in extra light, or both. Which one explains the fading eclipses?
A slow wave (one and two turns per orbit) is free in each sector; the part of the misfit that is the same in all sectors is taken out (common=1) or not (common=0)."""
import pickle,sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
LC=pickle.load(open('lc.pkl','rb'));SS=[16,17,56,57,76,77,83,84];NBN=240
NR,NA=24,1
def cover(z,rs,ro,u):
    """light lost from a limb-darkened disc rs behind a disc ro at centre distance z (rings)"""
    e=np.linspace(0,1,NR+1);r=rs*np.sin((e[1:]+e[:-1])/2*np.pi/2);A=np.diff((rs*np.sin(e*np.pi/2))**2);w=A*(1-u+u*np.sqrt(1-(r/rs)**2));w/=w.sum()
    z=np.maximum(z,1e-9)[:,None];c=(z*z+r*r-ro*ro)/(2*z*r);return (np.arccos(np.clip(c,-1,1))/np.pi)@w
GR=np.linspace(-.5,.5,4001);OFF=.0062
def curve(r1,r2,J,inc,u,dt):
    """light without wave; star 1 is hidden at phase 0. J = share of star 2"""
    ci=np.cos(np.radians(inc));z=np.sqrt(np.sin(2*np.pi*GR)**2+(ci*np.cos(2*np.pi*GR))**2);f=np.ones(len(GR));near=abs(GR)<.25;z2=np.sqrt(np.sin(2*np.pi*(GR-OFF))**2+(ci*np.cos(2*np.pi*(GR-OFF)))**2)
    f[near]-=(1-J)*cover(z[near],r1,r2,u);f[~near]-=J*cover(z2[~near],r2,r1,u)
    n=max(1,int(round(dt/3.693602*4000)));return np.convolve(np.r_[f[-51:-1],f,f[1:51]],np.ones(n)/n if n%2 else np.r_[.5,np.ones(n-1),.5]/n,'same')[50:-50]
def data(rad=0):
    o=[]
    for s in SS:
        _,_,t,ph,y,sd,dt,T=[x for x in LC if x[0]==s and x[1]==rad][0];x=(ph+.5)%1-.5;b=np.minimum(((x+.5)*NBN).astype(int),NBN-1);n=np.bincount(b,minlength=NBN);Y=np.bincount(b,y,NBN)/np.maximum(n,1);X=np.bincount(b,x,NBN)/np.maximum(n,1)
        o.append(dict(s=s,t=t.mean(),x=x,b=b,n=n,Y=Y,X=X,dt=dt,sd=sd))
    return o
D=None
def resid(p,mode,common,u,full=False,Ds=None):
    """p: r1 r2 J, 8 shifts (x1e-3 turn), then tilts and/or extra light"""
    Ds=Ds or D;k=len(Ds);r1,r2,J=p[:3];sh=p[3:3+k]/1e3;q=p[3+k:]
    if mode=='tilt':inc,l=q[:k],np.full(k,q[k])
    elif mode=='light':inc,l=np.full(k,q[k]),q[:k]
    elif mode=='none':inc,l=np.full(k,q[0]),np.full(k,q[1])
    else:inc,l=q[:k],q[k:]
    R=[]
    for d,i,ll,a in zip(Ds,inc,l,sh):
        m=np.interp((d['x']-a+.5)%1-.5,GR,curve(r1,r2,J,i,u,d['dt']));m=np.bincount(d['b'],m,NBN)/np.maximum(d['n'],1);m=m*(1-ll)+ll;X=2*np.pi*(d['X']-a);B=np.c_[np.ones(NBN),np.cos(X),np.sin(X),np.cos(2*X),np.sin(2*X)]*m[:,None];w=np.sqrt(np.minimum(d['n'],SIG0))
        c=np.linalg.lstsq(B*w[:,None],d['Y']*w,rcond=None)[0];R.append(d['Y']-B@c)
    R=np.array(R);W=np.array([np.minimum(d['n'],SIG0)/max(1,1) for d in Ds],float);W=W/np.median(W,1)[:,None]/ERR**2*(W>0)
    if common:R=R-(R*W).sum(0)/W.sum(0)
    return R if full else (R*np.sqrt(W)).ravel()
SIG0=1e9;ERR=6e-4                      # typical scatter of a bin, checked below
def start(mode,k):
    p=[.117,.116,.45]+[0.]*k
    return np.array(p+{'tilt':list(np.linspace(86,84,k))+[.1],'light':list(np.linspace(.1,.4,k))+[85.],'none':[85.,.1],'both':list(np.linspace(86,84,k))+[.1]*k}[mode])
def job(a):
    mode,common,u,rad,fixl=a;global D;D=data(rad);k=len(D);p0=start(mode,k)
    lo=np.r_[[.05,.05,.1],[-20]*k,{'tilt':[75]*k+[0],'light':[-.3]*k+[75],'none':[75,0],'both':[75]*k+[-.3]*k}[mode]];hi=np.r_[[.25,.25,.9],[20]*k,{'tilt':[90]*k+[.6],'light':[.7]*k+[90],'none':[90,.6],'both':[90]*k+[.7]*k}[mode]]
    f=lambda p:resid(p,mode,common,u)
    if fixl is not None:
        j=3+k+(k if mode=='tilt' else 0);keep=np.arange(len(p0))!=j;p0[j]=fixl
        def g(q):p=p0.copy();p[keep]=q;return f(p)
        r=least_squares(g,p0[keep],bounds=(lo[keep],hi[keep]),x_scale='jac');p=p0.copy();p[keep]=r.x
    else:r=least_squares(f,p0,bounds=(lo,hi),x_scale='jac');p=r.x
    return a,2*r.cost,p
if __name__=='__main__':
    A=[(m,c,.3,0,None) for c in(1,0) for m in('none','light','tilt','both')]+[(m,1,u,r,None) for m in('light','tilt') for u,r in((.15,0),(.5,0),(.3,1.8))]
    with Pool(9) as p:R=p.map(job,A,1)
    pickle.dump(R,open('tilt.pkl','wb'))
    for a,c,p in R:print(a,'chi2 %.0f'%c,'r %.3f %.3f share2 %.3f'%tuple(p[:3]),'| shifts [s]',(p[3:11]*1e-3*3.693602*86400).round(0),'|',p[11:].round(3),flush=True)
