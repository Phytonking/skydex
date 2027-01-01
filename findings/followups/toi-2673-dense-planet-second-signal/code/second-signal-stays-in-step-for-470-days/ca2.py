"""Is the calcium beat near 10.86 d real? Shuffles, parts, phase against the speed; and 10.87 d against its one-day copy 1.098 d"""
import numpy as np,spd as S,act as A
from multiprocessing import Pool
t=S.t; I=A.I; g=A.g; P1=S.cs(S.P1); Ca=A.Ca; E=np.full(len(t),.5); N=lambda y:(y-np.median(y))/y.std()*5
fr=np.arange(1/11.01,1/10.71,1/6000.); al=np.arange(1/60,.98,1/3000.)
def rss(y,X): b=np.linalg.lstsq(X,y,rcond=None)[0]; return ((y-X@b)**2).sum()
def gain(y,F): r0=rss(y,I); return max(len(y)/2*np.log(r0/rss(y,np.c_[I,S.cs(1/x)])) for x in F)   # same errors for all points: plain least squares is the best fit
def near(y): return gain(y,fr)
def shuf(s): r=np.random.default_rng(s); y=N(Ca).copy(); [y.__setitem__(g==k,r.permutation(y[g==k])) for k in (0,1)]; return near(y)
def whole(s): r=np.random.default_rng(s); y=N(Ca).copy(); [y.__setitem__(g==k,r.permutation(y[g==k])) for k in (0,1)]; return gain(y,al)
v,e=A.o('v'),A.o('e'); f1=np.arange(1/10.98,1/10.76,1/5000.); f2=np.arange(1/1.1005,1/1.0955,1/5000.)
def race(y): X=np.c_[I,P1]; h=lambda F:max(A.L(y,e,np.c_[X,S.cs(1/x)])[0] for x in F); return h(f1)-h(f2)
def sim(a): P,s=a; r=np.random.default_rng(s); return P,race(7.5*np.cos(2*np.pi*(t/P+r.random()))+7.3*np.cos(2*np.pi*t/S.P1)+r.normal(0,np.hypot(e,3.57)))
if __name__=='__main__':
    with Pool(9) as p: a=np.array(p.map(shuf,range(900),chunksize=20)); b=np.array(p.map(whole,range(90),chunksize=2)); c=p.map(sim,[(P,s) for P in (10.876,1.0976) for s in range(99)],chunksize=5)
    n=near(N(Ca)); print('calcium near 10.86 d: gain %.1f; shuffled: as good %d of 900'%(n,(a>=n).sum())); print('best calcium peak anywhere %.1f; shuffled best peak anywhere: as good %d of 90'%(gain(N(Ca),al),(b>=gain(N(Ca),al)).sum()))
    for nm,k in (('first run',g==0),('second run',g==1),('signal/noise above median',S.sn>=np.median(S.sn)),('below median',S.sn<np.median(S.sn))):
        o=[]
        for y,X,er in ((N(Ca),np.ones((len(t),1)),E),(v,np.c_[np.ones(len(t)),P1],e)):
            X=np.c_[X,S.cs(10.86)]; T=S.t; S.e=er[k]; L,s,z=S.lnL(y[k],X[k]); W=1/(er[k]**2+s*s); C=np.linalg.inv((X[k]*W[:,None]).T@X[k]); o.append((np.hypot(*z[-2:]),np.sqrt(C[-1,-1]),np.degrees(np.arctan2(z[-1],z[-2]))%360))
        print('  %-26s calcium wave %.1f +- %.1f (scatter = 5) phase %.0f | speed K %.1f +- %.1f phase %.0f'%(nm,*o[0],*o[1]))
    print('calcium against signal/noise: r %.2f'%np.corrcoef(Ca,S.sn)[0,1])
    y=N(Ca); X=np.c_[I,P1]; l0=A.L(v,e,X)[0]; print('speed gains: calcium as extra number %+.1f, 10.86-d wave %+.1f, wave when calcium is already in %+.1f'%(A.L(v,e,np.c_[X,y])[0]-l0,A.L(v,e,np.c_[X,S.cs(10.87)])[0]-l0,A.L(v,e,np.c_[X,y,S.cs(10.87)])[0]-A.L(v,e,np.c_[X,y])[0]))
    for P in (10.876,1.0976): x=np.array([q for a,q in c if a==P]); print('true period %.3f: 10.87 d leads by %.1f +- %.1f; real lead %.1f; lead at least that in %d of 99'%(P,x.mean(),x.std(),race(v),(x>=race(v)).sum()))
