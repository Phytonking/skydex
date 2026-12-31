"""Outer orbit from the crossing times. Models:
 fixed : two straight clocks with one period (round or stretched orbit that does not turn)
 turn  : stretched orbit whose long axis turns steadily (e, w0, dw/dt)
 +inner: each crossing may be made by either star of the inner pair, displaced by K1 or -K2 days times sin(inner phase + s)
Noise per crossing is fitted. python3 orb.py"""
import numpy as np,data
from scipy.optimize import minimize
from multiprocessing import Pool
E=np.genfromtxt('events.csv',delimiter=',',names=True); t=E['time']; day=(t-9924.2+3)%143.3-3; B=day>40; PR=(143.3,9924.4)
def ecl(e,w,P,T0,k,B):
    """time of crossing k: A at true anomaly 90deg-w, B at -90deg-w; T0 = time of A at the reference w for k=0 (mean clock)"""
    nu=np.where(B,-np.pi/2-w,np.pi/2-w)
    Ea=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2)); M=Ea-e*np.sin(Ea); return M
def times(p,law):
    P,T0,e,w0,wd=p[:5]; w=w0+wd*(t-9900)/36525 if law=='turn' else np.full(len(t),w0)
    M=ecl(e,w,P,T0,None,B)+w   # mean longitude measured from the node direction, steady clock
    k=np.round((t-T0)/P-M/2/np.pi); return T0+P*(k+M/2/np.pi)
def like(p,law,inn):
    e=p[2]
    if not(0<=e<.9) or abs(p[0]-143.3)>1.5: return 1e9
    s=np.exp(p[5]); 
    if not .02<s<10: return 1e9
    r=t-times(p,law)
    if inn:
        x=np.sin(2*np.pi*((t-data.TI)/data.PI)+p[8]); a=-.5*((r-p[6]*x*np.where(B,-1,1))/s)**2; b=-.5*((r+p[7]*x*np.where(B,-1,1))/s)**2
        return -np.sum(np.logaddexp(a,b)-np.log(2)-np.log(s))
    return np.sum(.5*(r/s)**2+np.log(s))
def fit(a):
    seed,law,inn=a; g=np.random.default_rng(seed); best=(1e9,None)
    p=np.array([143.3+g.normal(0,.05),9924.4+g.uniform(-70,70),g.uniform(.05,.6),g.uniform(-np.pi,np.pi),g.uniform(-6,6) if law=='turn' else 0,np.log(1.),1.,1.,0.])
    if inn: p[6:9]=g.uniform(.3,2),g.uniform(.3,2),g.uniform(-np.pi,np.pi)
    free=[0,1,2,3]+([4] if law=='turn' else [])+[5]+([6,7,8] if inn else []); st=np.array([.02,1,.05,.2,.4,.3,.3,.3,.5])
    f=lambda q:like(np.r_[[q[free.index(i)] if i in free else p[i] for i in range(9)]],law,inn)
    x=p[free]
    for _ in range(4):
        S=np.vstack([x]+[x+st[free]*(np.arange(len(free))==i) for i in range(len(free))]); r=minimize(f,x,method='Nelder-Mead',options=dict(initial_simplex=S,maxiter=2500,xatol=1e-5,fatol=1e-5)); x=r.x
    q=p.copy(); q[free]=x; return r.fun,q,len(free)
if __name__=='__main__':
    n=len(t); print('crossings',n,'A',(~B).sum(),'B',B.sum())
    with Pool(9) as p:
        for law,inn in (('fixed',0),('turn',0),('fixed',1),('turn',1)):
            R=sorted(p.map(fit,[(i,law,inn) for i in range(180)],chunksize=2),key=lambda r:r[0]); c,q,k=R[0]; print(law,'inner' if inn else '','2lnL %.1f'%(-2*c),'BIC %.1f'%(2*c+k*np.log(n)),'P %.4f e %.3f w(2023) %.0f deg turn %.1f deg/yr scatter %.2f d K1 %.2f K2 %.2f phase %.2f'%(q[0],q[2],np.degrees(q[3]),np.degrees(q[4])/100,np.exp(q[5]),*q[6:]),'| next',np.round([r[0] for r in R[1:5]],2))
            np.save(f'd/orb_{law}_{inn}.npy',np.array([np.r_[r[0],r[1]] for r in R[:30]]))
            r=t-times(q,law); print('   leftover (d):',' '.join('%s%+.1f'%('B' if b else 'A',x) for b,x in zip(B,r)))
