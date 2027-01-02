"""One star with a free spectrum in 32 Gaia spectra: size and phase of its swing at the eclipse period, and how broad its lines are."""
import two
from two import *
STEP=12.;LG=two.LG=np.arange(np.log(8474.),np.log(8696.),STEP/C);NG=two.NG=len(LG);DD=np.diff(np.eye(NG),2,axis=0);REG=DD.T@DD
def solve(t,D,v,sm=3000.,ridge=3.,full=False):
    M=REG*sm+np.eye(NG)*ridge;b=np.zeros(NG);yy=0
    for j,(lw,W,Q,q) in enumerate(D):
        k=np.arange(len(lw));i,f=rows(lw,v[j]);X=csr_matrix((np.r_[(1-f)*W,f*W],(np.r_[k,k],np.r_[i,i+1])),shape=(len(lw),NG));U=X.T@Q;M+=(X.T@X).toarray()-U@U.T;b+=X.T@q;yy+=q@q
    L=cho_factor(M);z=cho_solve(L,b);return (yy-b@z,z) if full else yy-b@z
def scan(t,D,sm,P_=P,T_=T0,Ks=np.arange(0,141,10),ps=np.arange(0,1,.05)):
    a=2*np.pi*(t-T_)/P_;return np.array([[solve(t,D,-K*np.sin(a-2*np.pi*q),sm) for q in ps] for K in Ks])
if __name__=='__main__':
    t,D=load();n=sum(len(d[0]) for d in D);print('spectra',len(t),'points',n,'S/N',np.round([np.median(d[1]) for d in D],1));a=2*np.pi*(t-T0)/P
    for sm in(300.,3000.,30000.):
        K=np.arange(-140,141,10.);c=np.array([solve(t,D,-k*np.sin(a),sm) for k in K]);s2=c.min()/n;i=c.argmin();q=np.polyfit(K[i-1:i+2],c[i-1:i+2]/s2,2);print('smooth',sm,'swing in step with the eclipses: K %.0f +- %.0f, better than none by %.1f'%(-q[1]/2/q[0],q[0]**-.5,(c[14]-c.min())/s2),'scale %.3f'%s2);print('   ',(c/s2-c.min()/s2).round(0).astype(int))
    R=scan(t,D,3000.)/s2;i,j=np.unravel_index(R.argmin(),R.shape);print('phase free: best K %d at phase offset %.2f, gain %.1f'%(10*i,.05*j,R[0,0]-R.min()))
    b=np.cos(a);print('phases',np.round(((t-T0)/P)%1,2))
