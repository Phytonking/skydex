"""Same least squares as faint.py, tabulated on a speed grid so that one trial orbit costs microseconds."""
from grid import *
from scipy.linalg import solve_triangular,cholesky
VG=np.arange(-300,301,3.)
class Tab:
    def __init__(s,T,L,sel=None,sm=30.):
        """L: loosened spectra"""
        s.sel=np.arange(len(L)) if sel is None else np.asarray(sel);M=np.eye(NG);d2=np.diff(np.eye(NG),2,axis=0);M+=sm*20*d2.T@d2;s.X=[];s.U=[]
        for j in s.sel:
            lw,W,Q,q=L[j];X=np.zeros((len(lw),NG));k=np.arange(len(lw));i,f=rows(lw,G0+KG*W_[j]);X[k,i]+=1-f;X[k,i+1]+=f;X*=W[:,None];X-=Q@(Q.T@X);M+=X.T@X;s.X.append(X)
            U=np.array([np.interp(lw-v/C,*T)*W for v in VG]).T;s.U.append(U-Q@(Q.T@U))
        s.L=cholesky(M,lower=True);s.Z=np.array([solve_triangular(s.L,X.T@U,lower=True).T for X,U in zip(s.X,s.U)]);s.A=np.array([(U*U).sum(0) for U in s.U]);s.data([L[j][3] for j in s.sel])
    def data(s,q):
        b=sum(X.T@y for X,y in zip(s.X,q));s.h=solve_triangular(s.L,b,lower=True);s.Y=np.array([U.T@y for U,y in zip(s.U,q)])-s.Z@s.h;s.c0=sum(y@y for y in q)-s.h@s.h
    def at(s,v):
        x=(v[s.sel]-VG[0])/3;i=np.clip(np.floor(x).astype(int),0,len(VG)-2);f=np.clip(x-i,0,1);k=np.arange(len(i));return ((1-f)[:,None]*s.Z[k,i]+f[:,None]*s.Z[k,i+1]).sum(0),((1-f)*s.A[k,i]+f*s.A[k,i+1]).sum(),((1-f)*s.Y[k,i]+f*s.Y[k,i+1]).sum()
    def gain(s,v):z,A,y=s.at(v);A=A-z@z;return np.sign(y)*y*y/A,y/A,A**-.5
    def map(s,a=KAs,b=KPs,dph=0.,g=G0):return np.array([[s.gain(vA(x,y,dph,g))[0] for y in b] for x in a])
TP=('F2','F3','F4','F5','F6','F7','F9','G2','G8','K3')
L=None
def job2(a):
    n,b=a;s=Tab(tpl(n,b),L);return a,s.map(),s.c0
if __name__=='__main__':
    L=prep(D)
    with Pool(9) as p:R=p.map(job2,[(n,b) for n in TP for b in(15,35,55,75)],1)
    SC=R[0][2]/NP;print('chi2 per point %.3f'%SC)
    for a,Z,c in R:
        Z=Z/SC;i,j=np.unravel_index(Z.argmax(),Z.shape)
        print(a,'best %.0f at KA %.0f KP %.0f'%(Z[i,j],KAs[i],KPs[j]),'| mirrored KA %.0f'%Z[::-1][i].max(),'| along KP:',' '.join('%d:%.0f'%(k,z) for k,z in zip(KPs[::2],Z[i][::2])),flush=True)
