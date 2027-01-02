"""What else varies: strongest waves left in the TESS light after the repeating eclipse curve is taken out, sector by sector."""
import numpy as np,pickle
from lc import raw,P
from times import har,T0
O=[o for o in pickle.load(open('times.pkl','rb')) if o[1]==1.5]
def resid(o,rad=1.5):
    s=o[0];t,f,b=raw(s,rad);f=f/np.median(f);c=o[8];ph=(t-T0)/P;T=har(ph)@c
    from times import blocks
    R=np.full(len(t),np.nan)
    for k in blocks(t):
        u=(t[k]-t[k].mean())/P;X=np.c_[T[k],u*T[k],u*u*T[k]];q=np.linalg.lstsq(X,f[k],rcond=None)[0];R[k]=(f[k]-X@q)/(X@q)
    g=np.isfinite(R)&(abs(R)<6*1.48*np.nanmedian(abs(R)));return t[g],R[g]
F=np.arange(.1,24,.002)
def spec(t,r):
    a=np.exp(-2j*np.pi*np.outer(F,t))@r*2/len(t);return abs(a)
if __name__=='__main__':
    for o in O:
        t,r=resid(o);r=r.copy();print('sector',o[0],'scatter %.4f'%r.std(),end=' | ')
        for i in range(7):
            A=spec(t,r);j=A.argmax();print('%.3f/d %.2f%%'%(F[j],100*A[j]),end='; ');X=np.c_[np.cos(2*np.pi*F[j]*t),np.sin(2*np.pi*F[j]*t)];r-=X@np.linalg.lstsq(X,r,rcond=None)[0]
        print('left %.4f'%r.std())
    print('orbit frequency %.4f/d; multiples'%(1/P),' '.join('%.3f'%(k/P) for k in range(1,13)))
