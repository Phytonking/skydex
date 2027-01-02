"""Both speed swings straight from Gaia's single spectra. Eclipse dates fix P, T and e cos w; free: K1, K2, e sin w. Each star has its own unknown spectrum."""
import numpy as np,multiprocessing as mp,sys
from scipy.optimize import minimize,brentq
import sp;from sp import spectra,orb
from two import mk
def setup(k):
    r,X,W,dv=spectra(k);t=r.t.to_numpy();n=X.shape[1];F=np.fft.rfft(X,axis=1);kk=np.arange(F.shape[1]);ok=(kk>=5)&(kk<=300);return t,F[:,ok],W,dv,kk[ok],n
class S:
    def __init__(s,k):
        s.k=k;s.t,s.F,s.W,s.dv,s.kk,s.n=setup(k);s.q=np.genfromtxt(f'c_{k}.csv',delimiter=',')[0][1:];s.s=mk(k);s.c2=(s.s.conj2(s.q)-s.q[1])/s.q[0]
        s.x0=(24.,20.,s.q[3]) if k=='s01' else (27.,27.,s.q[3]);s.ec={}
    def shape(s,es):
        es=float(np.clip(es,-.7,.4))
        f=lambda ec:(s.s.conj2([s.q[0],s.q[1],ec,es])-s.q[1])/s.q[0]-s.c2;ec=brentq(f,-.62,.62);return [s.q[0],s.q[1],ec,es]
    def ph(s,v):return np.exp(-2j*np.pi*np.outer(v/s.dv,s.kk)/s.n)
    def solve(s,K1,K2,G,F,w,reg=.005):
        w=w[:,None];A1,A2=s.ph(K1*G),s.ph(-K2*G);R=reg*w.sum();a=(w*abs(A1)**2).sum(0)+R;d=(w*abs(A2)**2).sum(0)+R;b=(w*np.conj(A1)*A2).sum(0);p=(w*np.conj(A1)*F).sum(0);z=(w*np.conj(A2)*F).sum(0);D=a*d-abs(b)**2;x=(d*p-b*z)/D;y=(a*z-np.conj(b)*p)/D;return (w*abs(F-x*A1-y*A2)**2).sum(),x,y,A1,A2
    def fit(s,F=None,w=None,reg=.005,x0=None):
        F=s.F if F is None else F;w=s.W if w is None else w;sc=s.sc if hasattr(s,'sc') else 1.;x0=x0 or s.x0
        f=lambda x:s.solve(x[0],x[1],orb(s.shape(x[2]),s.t),F,w,reg)[0]/sc+((x[2]-s.q[3])/.1)**2
        return minimize(f,x0,method='Nelder-Mead',options=dict(xatol=.005,fatol=.05,initial_simplex=[x0,(x0[0]+2,x0[1],x0[2]),(x0[0],x0[1]+4,x0[2]),(x0[0],x0[1],x0[2]+.03)]))
def job(a):
    k,kind,i=a;s=S(k);s.sc=SC[k];R=np.random.default_rng(i)
    if kind=='again':return k,kind,*s.fit(w=s.W*np.bincount(R.integers(0,len(s.t),len(s.t)),minlength=len(s.t))).x
    if kind=='plant':
        K1,K2,es=B[k][:2].tolist()+[B[k][2]];K2=i%4*10+5. if k=='s01' else K2
        G=orb(s.shape(es),s.t);_,x,y,_,_=s.solve(*B[k][:2],G,s.F,s.W);F=s.ph(K1*G)*x+s.ph(-K2*G)*y+np.sqrt(SC[k]/2/s.W)[:,None]*(R.normal(size=s.F.shape)+1j*R.normal(size=s.F.shape));return k,kind,*s.fit(F).x,K2
    if kind=='shift':
        s.t=s.t+i*s.q[0]/24;return k,kind,*s.fit().x,s.fit().fun,i
SC={};B={}
def main():
    for k in('s01','s03'):
        s=S(k);r=s.fit();SC[k]=r.fun/s.F.size;s.sc=SC[k];r=s.fit();B[k]=r.x;q=s.shape(r.x[2]);print(k,'K1 %.2f K2 %.2f e %.4f w %.1f misfit per point %.2f'%(r.x[0],r.x[1],np.hypot(*q[2:]),np.degrees(np.arctan2(q[3],q[2])),SC[k]*2/s.n))
        for reg in(.001,.02):x=s.fit(reg=reg).x;print('   other smoothing %g: %.2f %.2f %.3f'%(reg,*x))
        x=s.fit(x0=(24.,-10.,s.q[3]) if k=='s01' else (27.,-10.,s.q[3]));print('   start with both moving the same way: %.2f %.2f, misfit worse by %.0f'%(x.x[0],x.x[1],x.fun-s.fit().fun))
        G=orb(q,s.t)
        for K2 in(0,10,15,20,25,30):print('   K2 %d: worse by %.0f'%(K2,min(s.solve(a,K2,G,s.F,s.W)[0] for a in np.arange(r.x[0]-3,r.x[0]+3,.25))/SC[k]-s.solve(r.x[0],r.x[1],G,s.F,s.W)[0]/SC[k]))
if __name__=='__main__':
    main()
    with mp.get_context('fork').Pool(8) as po:R=po.map(job,[(k,'again',i) for k in B for i in range(100)]+[(k,'plant',i) for k in B for i in range(40)],chunksize=2)
    for k in B:
        x=np.array([r[2:5] for r in R if r[0]==k and r[1]=='again']);print(k,'visits drawn again: K1 %.2f +- %.2f K2 %.2f +- %.2f e sin w %.3f +- %.3f'%(*np.c_[np.median(x,0),(np.percentile(x,84,0)-np.percentile(x,16,0))/2].ravel(),));np.savetxt(f'c_again_{k}.csv',x,delimiter=',',fmt='%.5f')
        x=np.array([r[2:6] for r in R if r[0]==k and r[1]=='plant'])
        for v in sorted(set(x[:,3])):y=x[x[:,3]==v];print('   invented, K1 %.2f K2 %.2f: found %.2f +- %.2f, %.2f +- %.2f'%(B[k][0],v,y[:,0].mean(),y[:,0].std(),y[:,1].mean(),y[:,1].std()))
        s=S(k);s.sc=SC[k];x=s.solve(B[k][0],B[k][1],orb(s.shape(B[k][2]),s.t),s.F,s.W);h=s.kk>=8;p=[(abs(v[h])**2).sum()**.5 for v in x[1:3]];print(k,'line strength of star 2 over both %.3f'%(p[1]/sum(p)))
