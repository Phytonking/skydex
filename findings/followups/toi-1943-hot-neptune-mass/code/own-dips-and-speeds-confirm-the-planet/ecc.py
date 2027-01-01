"""Is the orbit stretched? Three sets of speeds; stretched orbit against round orbit, a second wave, and made-up round orbits with the real dates"""
import numpy as np,rv as V
from scipy.optimize import minimize
from multiprocessing import Pool
t,T0,P,one=V.t,V.T0,V.P,V.one
def kep(h,k):
    ec=np.hypot(h,k); w=np.arctan2(k,h); nu=np.pi/2-w; E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(nu/2)); M=2*np.pi*(t-T0)/P+E-ec*np.sin(E); E=M.copy()
    for _ in range(25): E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    return np.cos(2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2))+w)+ec*np.cos(w)
g=np.linspace(-.5,.5,21); H=[(h+1e-6,k+1e-6) for h in g for k in g if np.hypot(h,k)<.52]; KEP=[kep(*h) for h in H]
def best(y,e,extra=()):
    L=[V.fit(y,e,np.column_stack([one,q,*extra])) for q in KEP]; i=int(np.argmax([l[0] for l in L])); return L[i],H[i]
def gain(y,e,extra=()): a=V.fit(y,e,np.column_stack([one,V.sn(P),*extra])); b,h=best(y,e,extra); return b[0]-a[0],np.hypot(*h),np.degrees(np.arctan2(h[1],h[0])),b[2][1],a
def sim(s):
    r=np.random.default_rng(s); y=8.3*V.sn(P)+r.normal(0,np.hypot(E0,S0)); return gain(y,E0)[:2]
if __name__=='__main__':
    o=V.o; f=np.arange(1/60,.98,1/2000)
    for n,y,e in (('entry speeds',V.pub,V.ep),('entry line list',V.ll-np.median(V.ll),V.el),('own, all',o('v'),o('e')),('own, blue',o('blue'),o('eb')),('own, middle',o('mid'),o('em')),('own, red',o('red'),o('er'))):
        G=gain(y,e); print('%-16s stretched orbit gains %.1f, e %.2f at angle %.0f, K %.1f (round: extra noise %.1f)'%(n,G[0],G[1],G[2],G[3],G[4][1]))
        if n in('entry speeds','own, all'):
            for nm,X0 in (('round',V.sn(P)),('stretched',KEP[int(np.argmax([V.fit(y,e,np.c_[one,q])[0] for q in KEP]))])):
                b=V.fit(y,e,np.c_[one,X0])[0]; A=np.array([V.fit(y,e,np.c_[one,X0,V.sn(1/x),V.cs(1/x)])[0]-b for x in f]); s=[]
                for i in np.argsort(A)[::-1]:
                    if all(abs(f[i]-x)>.006 for x,_ in s): s.append((f[i],A[i]))
                    if len(s)==5: break
                print('    second wave on top of the %s orbit:'%nm,' '.join('%.3f d (+%.1f)'%(1/x,a) for x,a in s))
    y,e=o('v'),o('e'); G=gain(y,e); E0,S0=e,max(G[4][1],.5)
    with Pool(6) as p: Q=np.array(p.map(sim,range(600),chunksize=10))
    print('made-up round orbits: gain >= %.1f in %d of 600; e at least %.2f in %d'%(G[0],(Q[:,0]>=G[0]).sum(),G[1],(Q[:,1]>=G[1]).sum()))
    j=[gain(y[k],e[k])[:3] for k in []]; 
    print('leave one out:',end=' ')
    a0=V.fit(y,e,np.c_[one,V.sn(P)]); i=int(np.argmax([V.fit(y,e,np.c_[one,q])[0] for q in KEP])); b0=V.fit(y,e,np.c_[one,KEP[i]])
    for m in range(len(t)): k=np.arange(len(t))!=m; print('%.1f'%(max(V.fit(y[k],e[k],np.c_[one,q][k],t[k])[0] for q in KEP)-V.fit(y[k],e[k],np.c_[one,V.sn(P)][k],t[k])[0]),end=' ')
    print()
