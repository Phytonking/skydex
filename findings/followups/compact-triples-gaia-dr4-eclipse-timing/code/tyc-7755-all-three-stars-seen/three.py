"""Three stars at once: C has a free spectrum, A and B (the eclipsing pair) are template stars. All swings free."""
from faint import *
from scipy.linalg import solve_triangular,cholesky
from scipy.optimize import minimize
VG=np.arange(-330,271,4.);SCL=.69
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
if __name__=='__main__':
    def j(a):
        KC,ta,tb,ba,bb=a;s=Three(KC,tpl(ta,ba),tpl(tb,bb));o=best(s,two=False,free=(1,1,0,1,1));w=max((best(s,(o[1][0],o[1][1],k,o[1][3],o[1][4])) for k in(90,130,170)),key=lambda r:r[0]);return a,tot(s,o[0]),o,tot(s,w[0]),w
    A=[(k,'F7','G2',40,40) for k in(14,18,22,26,30)]+[(22,x,y,40,40) for x,y in(('F5','G2'),('F5','F7'),('G2','G2'),('F7','G8'),('F7','K3'),('F7','F7'))]+[(22,'F7','G2',a,b) for a,b in((25,40),(55,40),(40,20),(40,60))]
    with Pool(9) as p:R=p.map(j,A,1)
    b0=min(r[3] for r in R)
    for a,c1,o,c2,w in R:print(a,'| A only: chi2 %.1f KA %.1f KP %.1f ph %.3f g %.1f share %.3f'%(c1-b0,o[1][0],o[1][1],o[1][3]/100,o[1][4],o[2][0]),'| A+B: %.1f KA %.1f KP %.1f KB %.1f ph %.3f g %.1f shares %.3f %.3f'%(c2-b0,*w[1][:3],w[1][3]/100,w[1][4],*w[2]))
