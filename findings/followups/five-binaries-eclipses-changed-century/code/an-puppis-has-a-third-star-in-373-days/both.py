"""Outer orbit of AN Pup: eclipse times (light travel) alone, Gaia positions alone, and both with one clock (period, ovalness, closest approach).
Times: straight clock + gap between the two kinds of eclipse + two size constants. Positions: path, parallax + four size constants."""
import numpy as np,pickle,sys
from multiprocessing import Pool
from scipy.optimize import minimize
from outer import S as Sky,kepl,load,elements
SRC=sys.argv[1] if len(sys.argv)>1 and sys.argv[1].endswith('.pkl') else 'clean.pkl'
T0,PB,E=[o for n,r,o in pickle.load(open(SRC,'rb')) if n=='an' and r==2.][0]
def sect():
    o=[]
    for h,R in zip((0,1),E):
        v=np.concatenate([[r[2]*1440-np.median([q[2]*1440 for q in R if q[0]==s]) for r in R if r[0]==s] for s in sorted({r[0] for r in R})]);sg=1.48*np.median(abs(v))*1.1
        for s in sorted({r[0] for r in R}):
            x=[(T0+(r[1]+h*.5)*PB,r[2]*1440) for r in R if r[0]==s];x=np.array(x);m=np.median(x[:,1]);x=x[abs(x[:,1]-m)<4*sg]
            o.append((x[:,0].mean(),x[:,1].mean(),np.hypot(sg/len(x)**.5,.15),h,s))
    return np.array(o)
L=sect()
class Tim:
    def __init__(s,L):s.t,s.y,s.e,s.h=L[:,0],L[:,1],L[:,2],L[:,3]
    def A(s,x):
        B=np.c_[np.ones(len(s.t)),(s.t-3500)/1000,s.h]
        if x is None:return B
        a,b=kepl(2*np.pi*(s.t-x[2])/x[0],x[1]);return np.c_[B,a,b]
    def chi(s,x,y=None,full=False):
        y=s.y if y is None else y;A=s.A(x);w=1/s.e;z=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];c=(((y-A@z)*w)**2).sum();return (c,z,y-A@z) if full else c
D=load('X','d/an');G=Sky(D);J=Tim(L)
ES=(0.,.2,.4,.6);NP=12
def grid(P):
    a=[];b=[]
    for e in ES:
        for f in ((0,) if e==0 else np.arange(NP)/NP):
            x=(P,e,2500+f*P);a.append(J.chi(x));b.append(G.lnl(x,.055))
    a,b=np.array(a),np.array(b);return P,a.min(),b.min(),(a+b).min(),a[0],b[0],a[0]+b[0]
if __name__=='__main__':
    print('sector means (minutes):');[print('  %d %s %.1f %+.2f +- %.2f'%(r[4],('main','second')[int(r[3])],r[0],r[1],r[2])) for r in L]
    print('times, no outer orbit: chi2 %.1f for %d'%(J.chi(None),len(L)-3),'| positions, no orbit: %.1f'%G.lnl(None,.055))
    P=1/np.arange(1/1600,1/40,1/25000.)
    with Pool(9) as p:Z=np.array(p.map(grid,P,8))
    np.save('grid.npy',Z)
    for nm,j in(('times, oval allowed',1),('positions, oval allowed',2),('both, oval allowed',3),('times, circle',4),('positions, circle',5),('both, circle',6)):
        v=Z[:,j];o=[]
        for i in np.argsort(v):
            if all(abs(1/P[i]-1/P[k])>1/3500 for k in o):o.append(i)
            if len(o)==8:break
        print('%-24s best %.1f:'%(nm,v.min()),' '.join('%.1f(+%.1f)'%(P[i],v[i]-v.min()) for i in o),flush=True)
