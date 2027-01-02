"""Same eclipse timing as lcs.py, after taking slow waves out of the light curves. Waves closer than 0.045 per day to a multiple of the orbital frequency are left in: they cannot be told from the eclipse curve."""
import numpy as np,pickle,sys
from multiprocessing import Pool
import lcs
from stars import S
raw0=lcs.raw;NW=6
T={(n,r):o for n,r,o in pickle.load(open('times.pkl','rb'))}
def raw(n,s,rad,full=False):
    z=raw0(n,s,rad)
    if z is None or T[n,rad] is None:return z
    t,f=z;P=T[n,rad][1];fo=1/P;u=(t-t.mean())/np.ptp(t)*2;ph=(t-T[n,rad][0])/P
    nh=15;B=np.c_[np.ones(len(t)),np.array([g(2*np.pi*k*ph) for k in range(1,nh+1) for g in(np.cos,np.sin)]).T,np.array([u**k for k in range(1,6)]).T]
    fr=np.arange(.12,3,.01);fr=fr[abs(fr/fo-np.round(fr/fo))*fo>.045];F=[];ok=np.ones(len(t),bool)
    for it in range(NW+1):
        X=np.c_[B,np.array([g(2*np.pi*x*t) for x in F for g in(np.cos,np.sin)]).T] if F else B
        for _ in range(4):
            c=np.linalg.lstsq(X[ok],f[ok],rcond=None)[0];r=f-X@c;sd=1.48*np.median(abs(r[ok]));ok=abs(r)<5*sd
        if it==NW:break
        g=[x for x in fr if all(abs(x-y)>.04 for y in F)];A=[abs((r[ok]*np.exp(-2j*np.pi*x*t[ok])).sum()) for x in g];F.append(g[int(np.argmax(A))])
    w=X[:,B.shape[1]:]@c[B.shape[1]:]
    return (t,f-w) if not full else (t,f,w,F,sd)
if __name__=='__main__':
    lcs.raw=raw
    with Pool(8) as p:O=list(p.imap(lcs.work,[(n,2.) for n in S],1))
    pickle.dump(O,open('clean.pkl','wb'))
    for n,rad,o in O:
        T0,P,E=o;print(n,'P %.7f T0 %.4f'%(P,T0))
        for nm,R in zip(('main  ','second'),E):
            print('   ',nm,' | '.join('%d: %+.2f+-%.2f (%d) %.1f%%'%(s,np.mean(x),np.std(x,ddof=1)/len(x)**.5,len(x),100*np.mean([r[4] for r in R if r[0]==s])) for s in lcs.SS if len(x:=np.array([r[2] for r in R if r[0]==s])*1440)>1),flush=True)
