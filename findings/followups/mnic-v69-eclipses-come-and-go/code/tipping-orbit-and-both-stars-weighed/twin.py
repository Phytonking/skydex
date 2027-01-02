"""As two.py, but both stars share one free spectrum shape (they are near twins): shares a and 1-a of the light. This ties the two speeds to one zero point."""
import two
from two import *
STEP=6.;two.STEP=STEP;LG=two.LG=np.arange(np.log(8474.),np.log(8696.),STEP/C);NG=two.NG=len(LG);DD=np.diff(np.eye(NG),2,axis=0);REG=DD.T@DD
SEL=None
class Twin:
    def __init__(s,t,D,a=.535,sm=1000.,ridge=3.,T0_=None):
        s.t,s.D,s.a=t,D,a;s.sn=np.sin(2*np.pi*(t-(T0_ or T0))/P);s.M0=REG*sm+np.eye(NG)*ridge;s.yy=sum(d[3]@d[3] for d in D)
    def solve(s,K1,K2,dv=None,jac=False):
        n=len(s.t);dv=np.zeros(n) if dv is None else dv;M=s.M0.copy();b=np.zeros(NG);XX=[];UU=[]
        for j,d in enumerate(s.D):
            lw,W,Q,q=d;k=np.arange(len(lw));r=[];c=[];x=[]
            for w,v in((s.a,dv[j]-K1*s.sn[j]),(1-s.a,dv[j]+K2*s.sn[j])):i,f=rows(lw,v);r+=[k,k];c+=[i,i+1];x+=[w*(1-f)*W,w*f*W]
            X=csr_matrix((np.concatenate(x),(np.concatenate(r),np.concatenate(c))),shape=(len(lw),NG));S=(X.T@X).tocoo();M[S.row,S.col]+=S.data;UU.append(X.T@Q);XX.append(X);b+=X.T@q
        U=np.concatenate(UU,1);M-=U@U.T;L=cho_factor(M,overwrite_a=True,check_finite=False);z=cho_solve(L,b);s.z=z;c=s.yy-b@z
        if not jac:return c
        A=np.zeros((NG,n+2));H=np.zeros((n+2,n+2));g=np.zeros(n+2);h=6.
        for j,d in enumerate(s.D):
            lw,W,Q,q=d;r=q-XX[j]@z;r-=Q@(Q.T@r);e=[]
            for w,v in((s.a,dv[j]-K1*s.sn[j]),(1-s.a,dv[j]+K2*s.sn[j])):u=w*(np.interp(lw-(v+h)/C,LG,z)-np.interp(lw-(v-h)/C,LG,z))/2/h*W;e.append(u-Q@(Q.T@u))
            J=np.c_[e[0]+e[1],-e[0]*s.sn[j],e[1]*s.sn[j]];ix=[j,n,n+1];H[np.ix_(ix,ix)]+=J.T@J;A[:,ix]+=XX[j].T@J;g[ix]+=J.T@r
        H-=A.T@cho_solve(L,A);return c,g,H
    def best(s,x=(110,110),dv=None,it=6):
        x=np.array(x,float);n=len(s.t)
        for _ in range(it):c,g,H=s.solve(*x,dv=dv,jac=True);dx=np.linalg.solve(H[n:,n:],g[n:]);x=x+np.clip(dx,-15,15)
        return s.solve(*x,dv=dv),x,np.sqrt(np.diag(np.linalg.inv(H[n:,n:])))
def data():
    t,D=load();ph=((t-T0)/P)%1;k=[j for j in range(len(t)) if .03<ph[j]<.97 and abs(ph[j]-.506)>.03];return t[k],[D[j] for j in k]
def mass(K1,K2):f=1.03615e-7*P*(K1+K2)**2/.9953**3;return f*K2,f*K1
if __name__=='__main__':
    from multiprocessing import Pool
    t,D=data();F=Twin(t,D);print('spectra used',len(t));G=[(a,b) for a in range(0,181,20) for b in range(0,181,20)]
    with Pool(9) as p:R=np.array(p.starmap(F.solve,G,2)).reshape(10,10)
    print((R-R.min()).round(0).astype(int),R.min())
    for a in(.45,.535,.6):
        F=Twin(t,D,a);c,x,e=F.best();print('share',a,'chi2 %.1f'%c,'K',x.round(1),e.round(1),'masses',np.round(mass(*x),2))
    for sh in(.1,-.1,.25,.5):print('clock off by',sh,Twin(t,D,T0_=T0+sh*P).best()[:2])
