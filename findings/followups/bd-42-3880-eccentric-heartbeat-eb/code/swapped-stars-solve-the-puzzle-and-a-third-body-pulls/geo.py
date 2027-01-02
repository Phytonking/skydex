"""Can two nearly equal stars on the orbit from the speeds give a 5.8% and a 1.35% eclipse, 5.04 and 4.20 hours wide? Two limb-darkened discs; radii and tilt free, orbit from the speeds, equal surface brightness or free."""
import numpy as np
from scipy.optimize import least_squares
from rv import nu
x=np.load('x1.npy');P=14.35094;e=np.hypot(x[2],x[3]);w1=np.arctan2(x[3],x[2]);AS=(x[4]+x[5])*P*86400*np.sqrt(1-e*e)/2/np.pi/695700
Uld=.45
# disc of the hidden star on rings
def lost(d,Rb,Rf):
    """part of the light of a disc Rb lost behind a disc Rf at distance d"""
    r=(np.arange(60)+.5)/60*Rb;I=1-Uld*(1-np.sqrt(1-(r/Rb)**2));c=(d[:,None]**2+r**2-Rf**2)/(2*np.maximum(d[:,None],1e-9)*r);a=np.arccos(np.clip(c,-1,1))/np.pi;return (a*I*r).sum(1)/(I*r).sum()
def curve(R1,R2,ci,J,kind,ew=None,ek=None):
    """kind 0: star 2 behind star 1; J = surface brightness of star 2 over star 1"""
    ee,w=(e,w1) if ew is None else ew;a=AS/np.sqrt(1-ci*ci);t=np.linspace(-.3,.3,301);tar=(-np.pi/2 if kind==0 else np.pi/2)-w;E=2*np.arctan2(np.sqrt(1-ee)*np.sin(tar/2),np.sqrt(1+ee)*np.cos(tar/2));tc=(E-ee*np.sin(E))/2/np.pi*P;v=nu(tc+t,P,0.,ee);r=a*(1-ee**2)/(1+ee*np.cos(v));th=v+w;d=r*np.sqrt(np.cos(th)**2+(np.sin(th)*ci)**2);L1,L2=R1**2,J*R2**2;y=(L2*lost(d,R2,R1) if kind==0 else L1*lost(d,R1,R2))/(L1+L2);return t,y
def four(R1,R2,ci,J,ew=None):
    o=[]
    for k in(0,1):
        t,y=curve(R1,R2,ci,J,k,ew);m=y.max();u=t[y>m/2] if m>0 else np.array([0,0]);i=np.where(y>m/2)[0]
        if m<=1e-6:o+=[0,0];continue
        # linear interpolation of the half-depth points
        l=np.interp(m/2,y[i[0]-1:i[0]+1],t[i[0]-1:i[0]+1]);h=np.interp(-m/2,-y[i[-1]:i[-1]+2],t[i[-1]:i[-1]+2]);o+=[100*m,24*(h-l)]
    return np.array(o)
OB=np.array([5.75,5.04,1.40,4.20]);ER=np.array([.1,.15,.05,.2])
def fit(J=None,ew=None,obs=OB):
    b=None
    for R1 in(2.,3.,4.):
        for R2 in(1.5,2.5,4.):
            for ci in(.08,.11,.15):
                p=[R1,R2,ci]+([1.] if J is None else []);f=lambda p:(four(p[0],p[1],p[2],p[3] if J is None else J,ew)-obs)/ER
                try:r=least_squares(f,p,bounds=([.5,.5,0]+[.02]*(J is None),[8,8,.3]+[3.]*(J is None)),diff_step=1e-3)
                except Exception:continue
                if b is None or r.cost<b.cost:b=r
    return b
if __name__=='__main__':
    print('orbit from speeds: e %.3f w1 %.1f, a sin i %.1f suns'%(e,np.degrees(w1)%360,AS));print('measured: main %.2f%% %.2f h, second %.2f%% %.2f h'%tuple(OB))
    for nm,J in(('equal surface brightness',1.),('free',None)):
        b=fit(J);p=b.x;JJ=1. if J else p[3];print('%s: R1 %.2f R2 %.2f suns, tilt %.2f deg, surface brightness 2/1 %.2f, light of star 2 over star 1 %.2f | gives %s | misfit %.1f'%(nm,p[0],p[1],np.degrees(np.arccos(p[2])),JJ,JJ*(p[1]/p[0])**2,np.round(four(*p[:3],JJ),2),2*b.cost))
    print('errors of the orbit: ',end='')
    g=np.random.default_rng(1);S=[]
    for _ in range(25):
        h,k=x[2]+g.normal()*.0075,x[3]+g.normal()*.0087;b=fit(1.,(np.hypot(h,k),np.arctan2(k,h)),OB+g.normal(size=4)*ER) if 0 else least_squares(lambda p:(four(*p,1.,(np.hypot(h,k),np.arctan2(k,h)))-OB-0)/ER,fit.p,bounds=([.5,.5,0],[8,8,.3]),diff_step=1e-3) if hasattr(fit,'p') else None
        if b is None:fit.p=globals()['fit'](1.).x;continue
        S.append([*b.x,2*b.cost])
    S=np.array(S);print('R1 %.2f +- %.2f R2 %.2f +- %.2f tilt %.2f +- %.2f misfit median %.1f lowest %.1f'%(S[:,0].mean(),S[:,0].std(),S[:,1].mean(),S[:,1].std(),np.degrees(np.arccos(S[:,2])).mean(),np.degrees(np.arccos(S[:,2])).std(),np.median(S[:,3]),S[:,3].min()))
    o2=np.array([5.72,5.32,1.39,4.49]);b=fit(1.,None,o2);p=b.x;print('with our own widths (5.32 and 4.49 h), equal surface brightness: R1 %.2f R2 %.2f tilt %.2f | gives'%(p[0],p[1],np.degrees(np.arccos(p[2]))),np.round(four(*p,1.),2),'misfit %.1f'%(2*b.cost))
