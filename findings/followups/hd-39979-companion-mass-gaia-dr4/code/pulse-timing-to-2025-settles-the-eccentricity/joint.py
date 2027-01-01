"""HD 39979: orbit from pulsation delays (TESS), from Gaia positions, and from both."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9);AU=499.004784
d=reduce_epochs(list(csv.DictReader(open('d/EPOCH_ASTROMETRY'))))
z=np.load('ph.npz');F,TM,PH,AM,EP=[z[k] for k in('F','TM','PH','AM','EP')]
yr=lambda b:(b-936.875)/365.25                    # Gaia time scale: years from 2017.5
BAD=[19]                                          # 3.59/d: not a pressure mode, useless for timing
K=[k for k in range(len(F)) if k not in BAD]
tt=yr(TM);DEL=np.array([-np.unwrap(PH[:,k])/(2*np.pi*F[k])*86400 for k in K]);ED=np.array([EP[:,k]/(2*np.pi*F[k])*86400 for k in K])
JT=np.zeros(len(K))
def tau(q,t):
    P,e,T,w,A=np.exp(q[0]),q[1],q[2],q[3],q[4];E=kepler(2*np.pi*((t-T)/P%1),e);return A*((np.cos(E)-e)*np.sin(w)+np.sqrt(1-e*e)*np.sin(E)*np.cos(w))
def rt(q,it,mk=None):
    m=tau(q,tt[it]);r=[]
    for k in (range(len(K)) if mk is None else mk):
        W=1/np.hypot(ED[k,it],JT[k]);A=np.c_[np.ones(len(it)),tt[it]]*W[:,None];y=(DEL[k,it]-m)*W;r.append(y-A@np.linalg.lstsq(A,y,rcond=None)[0])
    return np.concatenate(r)
def ra(q,ia,JA,extra=None):
    P,e,T,w,O,ci,a=np.exp(q[0]),q[1],q[2],q[3],q[5],q[6],q[7];E=kepler(2*np.pi*((d['t']-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);c,s,C,Z=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    R=(c*Z+s*C*ci)*X+(-s*Z+c*C*ci)*Y;D=(c*C-s*Z*ci)*X+(-s*C-c*Z*ci)*Y;S,Q=np.sin(d['psi']),np.cos(d['psi']);W=1/np.hypot(d['s'],JA);A=[S,Q,S*d['t'],Q*d['t'],d['f']]+(extra or []);A=np.array(A).T*W[:,None];y=(d['y']-a*(S*R+Q*D))*W;A,y=A[ia],y[ia];p=np.linalg.lstsq(A,y,rcond=None)[0];ra.plx=p[4];return y-A@p
XS=[.003,.03,.05,.1,5,.1,.05,.05];LO=[-3,0,-9,-20,0,-20,-.999,0];HI=[3,.95,9,20,900,20,.999,9]
def fit(use,it,ia,JA,q0,fix={},mk=None,extra=None):
    idx=[0,1,2,3]+([4] if 't' in use else [])+([5,6,7] if 'a' in use else []);idx=[i for i in idx if i not in fix]
    def full(z):q=np.array(q0,float);q[idx]=z;
    def f(z):
        q=np.array(q0,float);q[idx]=z
        for i,v in fix.items():q[i]=v
        return np.concatenate([rt(q,it,mk)] if use=='t' else [ra(q,ia,JA,extra)] if use=='a' else [rt(q,it,mk),ra(q,ia,JA,extra)])
    r=least_squares(f,np.array(q0,float)[idx],x_scale=np.array(XS)[idx],bounds=(np.array(LO)[idx],np.array(HI)[idx]),max_nfev=150);q=np.array(q0,float);q[idx]=r.x
    for i,v in fix.items():q[i]=v
    cov=np.linalg.pinv(r.jac.T@r.jac);er=np.zeros(8);er[idx]=np.sqrt(np.diag(cov));return 2*r.cost,q,er
def best(use,it,ia,JA,S,**k):return min((fit(use,it,ia,JA,s,**k) for s in S),key=lambda r:r[0])
P0=np.log(399.6/365.25);S0=[[P0,.45,T,w,95,O,s*.6,1.9] for T in(0,.37,.73) for w in(0,2,4) for s in(1,-1) for O in(0,2,4)]
ST=[[P0,.45,T,w,95,0,.5,1.9] for T in(0,.27,.55,.82) for w in(0,1.5,3,4.5)]
def jit(q,it):
    for k in range(len(K)):
        for j in np.r_[0,np.geomspace(2,2000,150)]:
            JT[k]=j
            if (rt(q,it,[k])**2).sum()<len(it)-2:break
def show(n,r,use):
    c,q,e=r;print('%-30s chi2 %.1f P %.2f+-%.2f e %.3f+-%.3f w %.1f+-%.1f T %.3f'%(n,c,np.exp(q[0])*365.25,np.exp(q[0])*365.25*e[0],q[1],e[1],np.degrees(q[3])%360,np.degrees(e[3]),q[2]%np.exp(q[0])),'A %.1f+-%.1f s'%(q[4],e[4]) if 't' in use else '','tilt %.1f+-%.1f O %.1f a %.3f+-%.3f plx %.3f'%(np.degrees(np.arccos(q[6])),np.degrees(e[6]/np.sqrt(1-q[6]**2)),np.degrees(q[5])%360,q[7],e[7],ra.plx) if 'a' in use else '')
def jast(q,ia):
    for j in np.geomspace(.003,1,200):
        if (ra(q,ia,j)**2).sum()<len(ia)-12:return j
if __name__=='__main__':
    it=np.arange(len(tt));ia=np.arange(len(d['y']));print('points',len(it),len(ia));JT[:]=40
    for _ in range(3):c=best('t',it,ia,1,ST);jit(c[1],it)
    c=best('t',it,ia,1,ST);print('extra scatter per mode (s)',dict(zip(np.round(F[K],2),np.round(JT))))
    show('pulsations',c,'t');jt=c[1]
    for nm,sel in(('pulsations, S1-39',tt<yr(2400)),('pulsations, S61-97',tt>yr(2400))):show(nm,best('t',it[sel],ia,1,ST),'t')
    JA=.05
    for _ in range(3):a=best('a',it,ia,JA,S0);JA=jast(a[1],ia)
    print('extra noise %.3f'%JA);a=best('a',it,ia,JA,S0);show('positions',a,'a')
    b=best('ta',it,ia,JA,[np.r_[jt[:5],O,s*.6,1.9] for s in(1,-1) for O in(0,1,2,3,4,5)]);show('both',b,'ta');print('sum of separate chi2',c[0]+a[0],'joint',b[0])
    np.savez('sol.npz',t=c[1],a=a[1],b=b[1],JT=JT,JA=JA)
