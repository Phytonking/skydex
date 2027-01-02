"""Do the eclipses of TIC 26692196 run early and late as Gaia's 1,053-day orbit says? All ZTF colours and both TESS sectors in one fit.
q = size of the delay in units of Gaia's (q=0 none, q=1 exactly Gaia's orbit with a dark third star; the sign is free because the sky cannot tell near from far)."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from data import ztf,tess,P,T0
from outer import kepl
GA=dict(P=1053.35,Tp=936.875-150.308,e=.6795,w=np.radians(168.788),i=np.radians(99.832),a=.52244/1.11107)
def delay(t,g=GA):
    X,Y=kepl(2*np.pi*(t-g['Tp'])/g['P'],g['e']);return g['a']*np.sin(g['i'])*499.005/60*(X*np.sin(g['w'])+Y*np.cos(g['w']))
S=ztf()+tess()
if __name__=='__main__' or True:
    Q=[]
    for n,t,f,e in S:
        ph=(t-T0)/P;x=(ph+.25)%.5-.25;k=abs(x)<.06;N=np.round(ph*2)/2
        sc=1.48*np.median(abs(f-1)[abs(x)>.04]);Q.append((n,t[k],f[k],np.hypot(e[k]*0+sc,0),(t-T0-N*P)[k],(np.round(ph[k]*2)%2==1),N[k]))
    TT=np.concatenate([q[1] for q in Q]);FF=np.concatenate([q[2] for q in Q]);SG=np.concatenate([np.full(len(q[1]),q[3]) for q in Q]);DT=np.concatenate([q[4] for q in Q]);SE=np.concatenate([q[5] for q in Q]);ID=np.concatenate([np.full(len(q[1]),i) for i,q in enumerate(Q)])
    BD={'zg':0,'zr':1,'zi':2,'T56':3,'T83':4};BN=np.array([BD[q[0]] for q in Q])[ID]
def resid(x,D,full=False,mask=None):
    """x: zero (min), rate (min per 1,000 d), log width, log steepness"""
    u=DT*1440-x[0]-x[1]*(TT-2800)/1000-D;sh=np.exp(-(abs(u)/np.exp(x[2]))**np.exp(x[3]));r=np.zeros(len(u));dep=[]
    c=0
    for i in range(len(Q)):pass
    for b in range(5):
        k=BN==b
        for s in(0,1):
            j=k&(SE==s);
            ids=ID[j];U=np.unique(ids);A=np.c_[sh[j],np.array([(ids==v)*1. for v in U]).T] if j.sum() else None
            if A is None:continue
            w=1/SG[j]*(1 if mask is None else mask[j]);z=np.linalg.lstsq(A*w[:,None],FF[j]*w,rcond=None)[0];q=(FF[j]-A@z)*w
            for _ in range(3):v=w/np.sqrt(1+(q/3)**2);z=np.linalg.lstsq(A*v[:,None],FF[j]*v,rcond=None)[0];q=(FF[j]-A@z)*w
            dep.append((b,s,-z[0]));r[j]=q
    c=(18*(np.sqrt(1+r*r/9)-1)).sum();return c if not full else (c,r,dep)
def fit(D,x0=(0,0,np.log(40.),np.log(2.)),mask=None):return minimize(lambda x:resid(x,D,mask=mask),x0,method='Nelder-Mead',options=dict(initial_simplex=np.array([np.array(x0)+d for d in([0]*4,[3,0,0,0],[0,2,0,0],[0,0,.15,0],[0,0,0,.2])]),maxiter=260,xatol=.01,fatol=.03))
def prof(a):q,D,x0=a;r=fit(q*D,x0);return q,r.fun,*r.x
if __name__=='__main__':
    D=delay(TT);b0=fit(0*D);print('points %d; no delay: misfit %.1f'%(len(TT),b0.fun),np.round(b0.x,2));q=np.arange(-2.5,3.01,.25)
    with Pool(8) as p:R=p.map(prof,[(v,D,b0.x) for v in q],1)
    for r in R:print('q %+.2f misfit %.1f (%+.1f)'%(r[0],r[1],r[1]-b0.fun))
    c=np.array([r[1] for r in R]);i=min(max(c.argmin(),1),len(q)-2);A=np.polyfit(q[i-1:i+2],c[i-1:i+2],2);print('best q %.2f +- %.2f, gain %.1f'%(-A[1]/2/A[0],A[0]**-.5,b0.fun-np.polyval(A,-A[1]/2/A[0])));x=R[c.argmin()][2:];print('zero, rate, width, steepness',np.round(x,2));print('light lost (colour, second?):',[(['g','r','i','T56','T83'][a],s,round(float(d),3)) for a,s,d in resid(x,q[c.argmin()]*D,True)[2]]);print('expected delays: half range %.1f min; in sector 56 %+.1f, sector 83 %+.1f'%(np.ptp(delay(np.linspace(0,1054,500)))/2,delay(np.array([2839.]))[0],delay(np.array([3572.]))[0]))
