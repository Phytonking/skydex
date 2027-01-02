"""Three stars at once: C has a free spectrum, A and B (the eclipsing pair) are template stars. All swings free."""
from faint import *
from scipy.linalg import solve_triangular,cholesky
from scipy.optimize import minimize
VG=np.arange(-330,271,4.);SCL=.737
class Three:
    def __init__(s,KC,TA,TB,sel=None,sm=30.,wob=None,D=D,W_=W_,KI=0.):
        """wob: add a free small shift of C on every date (C's spectrum from a first pass); KI not used"""
        s.sel=np.arange(len(D)) if sel is None else np.asarray(sel);M=np.eye(NG);d2=np.diff(np.eye(NG),2,axis=0);M+=sm*20*d2.T@d2;XX=[];UA=[];UB=[];qq=[];s.W=W_
        for j in s.sel:
            lw,W,Q,q=D[j];i,f=rows(lw,G0+KC*W_[j]+(wob[0][j] if wob is not None else 0));k=np.arange(len(lw))
            X=np.zeros((len(lw),NG));X[k,i]+=1-f;X[k,i+1]+=f;X*=W[:,None];X-=Q@(Q.T@X);M+=X.T@X;XX.append(X);qq.append(q)
            for T,o in((TA,UA),(TB,UB)):U=np.array([np.interp(lw-v/C,*T)*W for v in VG]).T;o.append(U-Q@(Q.T@U))
        s.X=XX;s.L=cholesky(M,lower=True);sol=lambda B:solve_triangular(s.L,B,lower=True)
        s.ZA=np.array([sol(X.T@U).T for X,U in zip(XX,UA)]);s.ZB=np.array([sol(X.T@U).T for X,U in zip(XX,UB)]);s.AA=np.array([(U*U).sum(0) for U in UA]);s.BB=np.array([(U*U).sum(0) for U in UB]);s.AB=np.array([a.T@b for a,b in zip(UA,UB)]);s.UA,s.UB=UA,UB;s.data(qq)
    def data(s,q):
        s.q=q;s.h=solve_triangular(s.L,sum(X.T@y for X,y in zip(s.X,q)),lower=True);s.yA=np.array([U.T@y for U,y in zip(s.UA,q)])-s.ZA@s.h;s.yB=np.array([U.T@y for U,y in zip(s.UB,q)])-s.ZB@s.h;s.c0=sum(y@y for y in q)-s.h@s.h
    def ix(s,v):x=(v-VG[0])/4;i=np.clip(np.floor(x).astype(int),0,len(VG)-2);return i,np.clip(x-i,0,1)
    def fit(s,va,vb=None):
        """gain in chi2 and light shares"""
        k=np.arange(len(s.sel));i,f=s.ix(va[s.sel]);z=((1-f)[:,None]*s.ZA[k,i]+f[:,None]*s.ZA[k,i+1]).sum(0);a=((1-f)*s.AA[k,i]+f*s.AA[k,i+1]).sum()-z@z;y=((1-f)*s.yA[k,i]+f*s.yA[k,i+1]).sum()
        if vb is None:return y*y/a/SCL,(y/a,0)
        m,g=s.ix(vb[s.sel]);zb=((1-g)[:,None]*s.ZB[k,m]+g[:,None]*s.ZB[k,m+1]).sum(0);b=((1-g)*s.BB[k,m]+g*s.BB[k,m+1]).sum()-zb@zb;yb=((1-g)*s.yB[k,m]+g*s.yB[k,m+1]).sum();c=((1-f)*(1-g)*s.AB[k,i,m]+f*(1-g)*s.AB[k,i+1,m]+(1-f)*g*s.AB[k,i,m+1]+f*g*s.AB[k,i+1,m+1]).sum()-z@zb
        N=np.array([[a,c],[c,b]]);r=np.array([y,yb]);x=np.linalg.solve(N,r);return r@x/SCL,x
def vab(s,q):
    """q = KA, KP, KB, phase/100, systemic speed"""
    sn=np.sin(2*np.pi*((t-T0)/P-q[3]/100));g=q[4]-q[1]*s.W;return g-q[0]*sn,g+q[2]*sn
def best(s,x0=(100,15,120,0,-44),free=(1,1,1,1,1),two=True):
    free=np.array(free,bool);x0=np.array(x0,float);st=np.array([10,6,15,2,4.])[free]
    def f(p):q=x0.copy();q[free]=p;va,vb=vab(s,q);return -s.fit(va,vb if two else None)[0]
    p0=x0[free];r=minimize(f,p0,method='Nelder-Mead',options=dict(initial_simplex=np.r_[[p0],p0+np.diag(st)],xatol=.02,fatol=.01,maxiter=2500));q=x0.copy();q[free]=r.x;va,vb=vab(s,q);return -r.fun,q,s.fit(va,vb if two else None)[1]
def tot(s,g):return s.c0/SCL-g
