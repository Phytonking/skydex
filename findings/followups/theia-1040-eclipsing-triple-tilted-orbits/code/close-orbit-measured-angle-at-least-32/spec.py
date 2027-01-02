"""Template stars against the 34 spectra: swing and line width of the bright star together; and where in the eclipse cycle the swing peaks."""
from two import *
from multiprocessing import Pool
from scipy.optimize import minimize
def broad(s,b,st=3.):
    n=max(int(b/st)+1,1);v=np.arange(-n,n+1)*st;x=np.clip(1-(v/b)**2,0,1);k=2*.5*np.sqrt(x)+.25*np.pi*x;k/=k.sum();return np.convolve(np.pad(s,n,mode='edge'),k,'valid')
def tpl(n,b):w,s=np.load(f'tpl_{n}.npy');g=np.isfinite(s);return np.log(w[g]),broad(s[g],b)-1
t,D=load();N=sum(len(d[0]) for d in D);YY=sum(d[3]@d[3] for d in D);VV=np.arange(-300,321,4.)
def tab(n,b):
    T=tpl(n,b);a=np.zeros((len(D),len(VV)));y=a*0
    for j,(lw,W,Q,q) in enumerate(D):
        U=np.array([np.interp(lw-v/C,*T)*W for v in VV]).T;U=U-Q@(Q.T@U);a[j]=(U*U).sum(0);y[j]=U.T@q
    return a,y
def gain(tb,v,w=None):
    a,y=tb;k=np.arange(len(v));x=(np.clip(v,-299,319)-VV[0])/4;i=x.astype(int);f=x-i;g=lambda z:((1-f)*z[k,i]+f*z[k,i+1]);A,Y=g(a),g(y);w=1 if w is None else w;return (Y*w).sum()**2/(A*w).sum(),(Y*w).sum()/(A*w).sum()
AN=2*np.pi*(t-T0)/P;GG=np.arange(-70,11,5.)
def row(a):
    n,b=a;tb=tab(n,b);KK=np.arange(-160,161,5.);c=np.array([max(gain(tb,g-K*np.sin(AN))[0] for g in GG) for K in KK]);return n,b,c,KK,tb
if __name__=='__main__':
    S2=1.
    with Pool(8) as p:R=p.map(row,[(n,b) for n in('F2','F4','F5','F7','F9','G2') for b in(5,20,30,40,50,65,90)],1)
    m=max(r[2].max() for r in R)
    for n,b,c,KK,tb in R:
        i=c.argmax();q=np.polyfit(KK[i-1:i+2],c[i-1:i+2]/S2,2);print('%s width %3d: misfit above best %.1f | K %.0f +- %.0f | better than no swing by %.1f'%(n,b,(m-c.max())/S2,-q[1]/2/q[0],(-q[0])**-.5,(c.max()-c[32])/S2))
    n,b,c,KK,tb=max(R,key=lambda r:r[2].max());rng=np.random.default_rng(0);sh=[]
    def top(an):return max(gain(tb,g-K*np.sin(an))[0] for g in GG[::2] for K in range(-160,161,10))-max(gain(tb,g+0*an)[0] for g in GG[::2])
    real=top(AN)/S2;sh=np.array([top(rng.permutation(AN)) for _ in range(300)])/S2;print('best template',n,b,'gain %.1f; 300 shuffles of the dates: highest %.1f'%(real,sh.max()))
    ps=np.arange(0,1,.05);z=[max(gain(tb,g-K*np.sin(AN-2*np.pi*q))[0] for g in GG for K in range(0,161,10))/S2 for q in ps];print('best phase offset %.2f, gain over in-step %.1f'%(ps[np.argmax(z)],max(z)-z[0]))
    B=[]
    for _ in range(200):
        w=np.bincount(rng.integers(len(t),size=len(t)),minlength=len(t))
        def f(x):
            return -gain(tb,x[1]-x[0]*np.sin(AN),w)[0]
        B.append(minimize(f,[90,-38],method='Nelder-Mead').x)
    print('redrawn dates: K %.0f (%.0f to %.0f)'%tuple(np.percentile(np.array(B)[:,0],[50,16,84])))
