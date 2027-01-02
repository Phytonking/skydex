"""Gaia speeds on the TESS eclipse clocks: orbit, place of the second eclipse, weight of the companion. Readings more than 5 errors off a robust fit are left out (one per star); test with wrong clocks."""
import numpy as np
from scipy.optimize import least_squares,brentq
from rv import load,rv,conj
CL={'a':(65.822433,3847.11438,.893),'c':(3.3798133,3838.00746,1.0),'d':(22.692773,3860.70058,1.051)}
B=([-.66,-.66,0,-500],[.66,.66,200,500])
def orb(q,P,T):p=[P,0,*q];p[1]=T-conj(p);return p
def go(t,v,s,P,T,j,loss,circ=False,st=None):
    b=None
    for e,w in ([(0.01,0)] if circ else [(.05,0),(.05,3),(.4,0),(.4,1.57),(.4,3.14),(.4,4.7)]):
        for K in((20,50) if st is None else (st,)):
            f=(lambda q:(rv(orb([0,1e-6,*q],P,T),t)-v)/np.hypot(s,j)) if circ else (lambda q:(rv(orb(q,P,T),t)-v)/np.hypot(s,j));x=[K,np.median(v)] if circ else [e*np.cos(w),e*np.sin(w),K,np.median(v)]
            r=least_squares(f,x,loss=loss,x_scale=[2,2] if circ else [.1,.1,2,2],bounds=([0,-500],[200,500]) if circ else B,max_nfev=100);b=r if b is None or r.cost<b.cost else b
    return b
def m2(K,P,e,M):f=1.0361e-7*K**3*P*(1-e*e)**1.5;return brentq(lambda m:m**3/(M+m)**2-f,1e-4,50)
def main():
    for n,(P,T,M) in CL.items():
        t,v,s=load(n).T;r=go(t,v,s,P,T,0,'cauchy');ok=abs((rv(orb(r.x,P,T),t)-v)/s)<5;t1,v1,s1=t[ok],v[ok],s[ok]
        for j in np.arange(0,12,.25):
            r=go(t1,v1,s1,P,T,j,'linear',st=r.x[2])
            if 2*r.cost<=len(t1)-4:break
        q=r.x;C=np.linalg.inv(r.jac.T@r.jac);rg=np.random.default_rng(3);S=rg.multivariate_normal(q,C,2000);S=S[np.hypot(S[:,0],S[:,1])<.8];X=np.array([(np.hypot(a,b),((conj(orb([a,b,K,g],P,T),True)-T)/P)%1,m2(max(K,1),P,np.hypot(a,b),M)) for a,b,K,g in S]);c=go(t1,v1,s1,P,T,j,'linear',True,q[2])
        pc=lambda x:'%.3f (%.3f to %.3f)'%tuple(np.percentile(x,[50,16,84]))
        print('%s: %d speeds, left out %d, extra scatter %.1f km/s, misfit %.1f; round orbit %.1f; mean %.1f, K %.1f +- %.1f km/s, e cos w %+.3f +- %.3f, e sin w %+.3f +- %.3f'%(n,len(t),(~ok).sum(),j,2*r.cost,2*c.cost,q[3],q[2],C[2,2]**.5,q[0],C[0,0]**.5,q[1],C[1,1]**.5));print('   ovalness',pc(X[:,0]),'| second eclipse at turn',pc(X[:,1]),'| companion if the main star weighs %.2f suns:'%M,pc(X[:,2]),'| for 10%% less or more: %.3f, %.3f'%(m2(q[2],P,np.hypot(*q[:2]),.9*M),m2(q[2],P,np.hypot(*q[:2]),1.1*M)),'| round orbit: K %.1f, %.3f suns'%(c.x[0],m2(c.x[0],P,0,M)))
        print('   eclipse moved through the turn:',' '.join('%.2f:%.0f'%(d,2*go(t1,v1,s1,P,T+d*P,j,'linear',st=q[2]).cost) for d in np.arange(.05,1,.1)))
if __name__=='__main__':main()
