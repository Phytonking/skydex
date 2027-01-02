"""Lines of the companion of V542 Lyrae: star templates on top of the bright star's free spectrum, moving the opposite way on the orbit. Negative K2 and shuffled dates are the controls."""
from cool import *
import cool
from orbit import load as gl,rv
p=np.load('orb.npy')[:6]
class MS(Model):
    def __init__(s,t,D,K1,sh,sm=3e5,ridge=3.):
        s._sh=sh;super().__init__(t,D,K1,sm,ridge)
def shape(t):q=p.copy();q[4]=1;q[5]=0;return -rv(q,t,1.67)
def make(t,D,sh,sm=3e5,ridge=3.,K1=62.4):
    m=Model.__new__(Model);m.t,m.D=t,D;m.sn=sh;M=REG*sm+np.eye(NG)*ridge;m.b=np.zeros(NG);m.yy=0;m.X=[]
    vb=-K1*shape(t)
    for j,(lw,W,Q,q) in enumerate(D):
        k=np.arange(len(lw));i,f=rows(lw,vb[j]);X=csr_matrix((np.r_[(1-f)*W,f*W],(np.r_[k,k],np.r_[i,i+1])),shape=(len(lw),NG));U=X.T@Q;M+=(X.T@X).toarray()-U@U.T;m.b+=X.T@q;m.yy+=q@q;m.X.append(X)
    m.L=cho_factor(M);m.z=cho_solve(m.L,m.b);m.c0=m.yy-m.b@m.z;m.n=sum(len(d[0]) for d in D);return m
vv=np.arange(-420,421,8.);KK=np.arange(-300,301,10.);GG=np.arange(-60,31,10.)
def scan(m,sh):Z=np.array([[m.gain(g+K*sh) for g in GG] for K in KK]);i,j=np.unravel_index(Z[:,:,0].argmax(),Z.shape[:2]);return KK[i],GG[j],Z[i,j,0],Z[i,j,1],Z[:,:,0].max(1)
def job(a):
    n,b=a;m=make(t,D,sh);m.prep(tpl(n,b),vv);r=scan(m,sh);s2=m.c0/m.n;rg=np.random.default_rng(3);S=[scan(m,sh[rg.permutation(len(t))]) for _ in range(12)];return a,s2,r,[x[2]/s2 for x in S]
if __name__=='__main__':
    t,D=data(lambda ph:np.arange(len(ph)));sh=shape(t)
    with Pool(9) as P_:
        for a,s2,r,S in P_.imap(job,[(n,b) for n in('A4','A9','F2','F5','F9','G2') for b in(30,80)],1):print(*a,'scale %.2f best K2 %d mean %d gain %.1f share %.4f | K2 -300..300 in 50s %s | shuffled best %.1f median %.1f'%(s2,*r[:2],r[2]/s2,r[3],(r[4][::5]/s2).round(0),max(S),np.median(S)),flush=True)
