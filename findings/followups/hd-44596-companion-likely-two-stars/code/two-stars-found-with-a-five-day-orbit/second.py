"""Share of a second star with the spectrum of a real template star, moving opposite to the pulsating star (swing K2, mean speed offset g2, turning speed b). The pulsating star's own spectrum is completely free."""
import numpy as np,sys,csv
from sep import *
from scipy.linalg import cho_factor,cho_solve
OR=dict(P=200.5,e=.55,w=np.radians(34.),T=-31.5)
SC=(19500/26619)
def broad(w,s,b):
    """turning star: rotation profile"""
    st=3.;n=max(int(b/st)+1,1)
    if b<4:return s
    v=np.arange(-n,n+1)*st;x=np.clip(1-(v/b)**2,0,1);k=2*(1-.6)*np.sqrt(x)+.5*np.pi*.6*x;k/=k.sum();return np.convolve(np.pad(s,n,mode='edge'),k,'valid')
def tpl(n,b):
    w,s=np.load(f'tpl_{n}.npy');g=np.isfinite(s);w,s=w[g],s[g];return np.log(w),broad(w,s,b)-1
class Fit:
    def __init__(s,D,t,K1,sm=30.,orb=OR):
        s.D=D;s.w=wave(t,orb);s.P=[];M=np.zeros((NG,NG));b=np.zeros(NG);yy=0
        for j,(tt,lw,y,e) in enumerate(D):
            i,f,ok=rows(lw,K1*s.w[j]);W=np.sqrt(1/e**2*ok);u=(lw-lw.mean())/np.ptp(lw);Q=np.linalg.qr(np.column_stack([0*u+1,u,u*u])*W[:,None])[0];X=np.zeros((len(lw),NG));r=np.arange(len(lw));X[r,i]+=1-f;X[r,i+1]+=f;X*=W[:,None];X-=Q@(Q.T@X);q=(y-1)*W;q-=Q@(Q.T@q);M+=X.T@X;b+=X.T@q;yy+=q@q;s.P.append((X,Q,W,q,lw))
        d2=np.diff(np.eye(NG),2,axis=0);M+=sm*20*d2.T@d2+np.eye(NG);s.L=cho_factor(M);s.b=b;s.a=cho_solve(s.L,b);s.c0=yy-b@s.a
    def add(s,V,T):
        """V: list of (speeds, template) summed"""
        c=np.zeros(NG);uu=uy=0
        for j,(X,Q,W,q,lw) in enumerate(s.P):
            u=sum(np.interp(lw-v[j]/C,a,b) for v,(a,b) in zip(V,T))*W;u=u-Q@(Q.T@u);c+=X.T@u;uu+=u@u;uy+=u@q
        h=cho_solve(s.L,c);n=uy-h@s.b;d=uu-c@h;return n/d,np.sqrt(SC/d),n*n/d/SC
def job(a):
    K1,names,B,K2,G2=a;O=load();D=prep(O);t=np.array([o[0] for o in O]);F=Fit(D,t,K1);o=[]
    for n in names:
        for b in B:
            T=tpl(n,b)
            for k in K2:
                for g in G2:f,e,x=F.add([-k*F.w+g+GAM],[T]);o.append((K1,n,b,k,g,f,e,x,F.c0/SC-x))
    return o
GAM=33.1
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(9) as p:R=sum(p.map(job,[(K1,['G2'],[5,30,80],np.arange(-100,101,10.),[-10,0,10]) for K1 in(22,25,28,31,34,37,40)]),[])
    R=np.array([(r[0],)+r[2:] for r in R],float);m=R[:,-1].min();print('best overall');
    for i in np.argsort(R[:,-1])[:12]:print('K1 %.0f b %.0f K2 %.0f g %.0f f %.3f+-%.3f gain %.1f  chi2 above best %.1f'%(*R[i,:-1],R[i,-1]-m))
    for b in(5,30,80):
        print('b',b,'chi2 above best, rows K1, columns K2 -100..100');print('\n'.join(' '.join('%6.0f'%(R[(R[:,0]==K)&(R[:,1]==b)&(R[:,2]==k),-1].min()-m) for k in np.arange(-100,101,10.)) for K in(22,25,28,31,34,37,40)))
        print('share at K1 34:',' '.join('%.3f'%R[(R[:,0]==34)&(R[:,1]==b)&(R[:,2]==k)&(R[:,3]==0),4][0] for k in np.arange(-100,101,10.)))
