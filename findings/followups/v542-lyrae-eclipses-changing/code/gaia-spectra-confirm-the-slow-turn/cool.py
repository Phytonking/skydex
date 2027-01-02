"""V542 Lyrae: the cool star's lines (template star) on top of the hot star's free, smooth spectrum. Swing K2 of the cool star, its light share and line width."""
import two
from two import *
from multiprocessing import Pool
STEP=15.;LG=two.LG=np.arange(np.log(8470.),np.log(8700.),STEP/C);NG=two.NG=len(LG);DD=np.diff(np.eye(NG),2,axis=0);REG=DD.T@DD
def broad(s,b,st=3.):
    n=max(int(b/st)+1,1);v=np.arange(-n,n+1)*st;x=np.clip(1-(v/b)**2,0,1);k=2*.5*np.sqrt(x)+.25*np.pi*x;k/=k.sum();return np.convolve(np.pad(s,n,mode='edge'),k,'valid')
def tpl(n,b):w,s=np.load(f'tpl_{n}.npy');g=np.isfinite(s);return np.log(w[g]),broad(s[g],b)-1
def data(keep=None):
    t,D=load();ph=((t-T0)/P)%1;k=np.where((ph>.07)&(ph<.93)&(abs(ph-.5)>.065))[0] if keep is None else keep(ph);return t[k],[D[j] for j in k]
class Model:
    """hot star: free spectrum moving with K1; cool star: template; continuum of each spectrum free"""
    def __init__(s,t,D,K1=40.,sm=3e5,ridge=3.):
        s.t,s.D=t,D;s.sn=np.sin(2*np.pi*(t-T0)/P);M=REG*sm+np.eye(NG)*ridge;s.b=np.zeros(NG);s.yy=0;s.X=[]
        for j,(lw,W,Q,q) in enumerate(D):
            k=np.arange(len(lw));i,f=rows(lw,-K1*s.sn[j]);X=csr_matrix((np.r_[(1-f)*W,f*W],(np.r_[k,k],np.r_[i,i+1])),shape=(len(lw),NG));U=X.T@Q;M+=(X.T@X).toarray()-U@U.T;s.b+=X.T@q;s.yy+=q@q;s.X.append(X)
        s.L=cho_factor(M);s.z=cho_solve(s.L,s.b);s.c0=s.yy-s.b@s.z;s.n=sum(len(d[0]) for d in D)
    def prep(s,T,vv):
        """for every spectrum and speed: products with the free spectrum projected out later"""
        s.vv=vv;s.R=[];s.A=[];s.Y=[]
        for j,(lw,W,Q,q) in enumerate(s.D):
            U=np.array([np.interp(lw-v/C,*T)*W for v in vv]).T;U=U-Q@(Q.T@U);s.R.append((s.X[j].T@U).T);s.A.append((U*U).sum(0));s.Y.append(U.T@q)
        s.R=np.array(s.R);s.A=np.array(s.A);s.Y=np.array(s.Y);F=cho_solve(s.L,s.R.reshape(-1,NG).T).T.reshape(s.R.shape);s.F=F;s.Yc=s.Y-s.R@s.z
    def gain(s,v,w=None):
        x=np.clip((v-s.vv[0])/(s.vv[1]-s.vv[0]),0,len(s.vv)-1.001);i=x.astype(int);f=x-i;k=np.arange(len(v));g=lambda Z:((1-f).reshape((-1,)+(1,)*(Z.ndim-2))*Z[k,i]+f.reshape((-1,)+(1,)*(Z.ndim-2))*Z[k,i+1]);r=g(s.R).sum(0);h=g(s.F).sum(0);a=g(s.A).sum()-r@h;y=g(s.Yc).sum();return np.sign(y)*y*y/a,y/a
if __name__=='__main__':
    t,D=data();print('spectra used',len(t));vv=np.arange(-420,421,6.)
    def job(a):
        n,b,K1=a;m=Model(t,D,K1);m.prep(tpl(n,b),vv);s2=m.c0/m.n;KK=np.arange(-300,301,10.);GG=np.arange(-80,41,10.);Z=np.array([[m.gain(g+K*m.sn) for g in GG] for K in KK]);i,j=np.unravel_index(Z[:,:,0].argmax(),Z.shape[:2]);return a,m.c0,s2,KK[i],GG[j],Z[i,j,0]/s2,Z[i,j,1],(Z[:,:,0].max(1)/s2)[::5].round(0)
    with Pool(8) as p:
        for r in p.imap(job,[(n,b,40.) for n in('A9','F2','F5','F9') for b in(30,55,80)]+[('F2',55,k) for k in(0.,20.,60.)],1):print(*r[0],'hot star alone chi2 %.0f scale %.2f'%r[1:3],'| best K2 %d mean %d gain %.0f share %.3f'%r[3:7],'| gain for K2 -300..300 in 50s',r[7],flush=True)
