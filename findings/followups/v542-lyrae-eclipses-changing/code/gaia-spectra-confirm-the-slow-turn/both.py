"""Both stars of V542 Lyrae: swing, mean speed, light share and line width of the companion; axis of the orbit from the companion alone; masses; redrawn dates."""
from comp import *
from scipy.optimize import minimize
t,D=data(lambda ph:np.arange(len(ph)));p0=np.load('orb.npy')[:6]
def sh2(h,k):q=p0.copy();q[2],q[3],q[4],q[5]=h,k,1,0;return -rv(q,t,1.67)
W1=np.ones(len(t))
def prep(n,b,K1=62.4):m=make(t,D,sh2(p0[2],p0[3]),K1=K1);m.prep(tpl(n,b),np.arange(-380,381,6.));return m
def best(m,free=False):
    """largest gain over swing, mean speed and (if free) the companion's own axis and ovalness"""
    f=lambda x:-m.gain(x[1]+x[0]*(sh2(*x[2:]) if free else sh2(p0[2],p0[3])))[0]/1e2
    x=[195.,-25.]+([p0[2],p0[3]] if free else []);r=minimize(f,x,method='Nelder-Mead',options=dict(initial_simplex=np.array([x]+[[q+(d if i==j else 0) for i,q in enumerate(x)] for j,d in enumerate([15,10,.05,.05][:len(x)])]),xatol=1e-3,fatol=1e-3));return r.x,-r.fun*1e2
def masses(K1,K2,e=.162,i=74.):M=1.03615e-7*2.91154*(K1+K2)**3*(1-e*e)**1.5/np.sin(np.radians(i))**3;return M*K2/(K1+K2),M*K1/(K1+K2)
def j1(a):
    n,b,K1=a;m=prep(n,b,K1);x,g=best(m);y,h=best(m,True);s=m.gain(x[1]+x[0]*sh2(p0[2],p0[3]))[1];sc=m.c0/m.n;return a,m.c0,sc,x,g,s,y,h
def j2(seed):
    """half of the dates at random"""
    global t,D
    T,DD=t,D;k=np.sort(np.random.default_rng(seed).permutation(len(T))[:len(T)//2]);t,D=T[k],[DD[i] for i in k]
    try:m=prep('F2',B0);x,g=best(m,True);return x
    finally:t,D=T,DD
B0=30
if __name__=='__main__':
    with Pool(7) as P_:
        for a,c0,sc,x,g,s,y,h in P_.imap(j1,[(n,b,62.4) for n in('A9','F2','F5','F9') for b in(8,20,30,45)]+[('F2',30,k) for k in(59.,65.)],1):
            print(*a,'K2 %.1f mean %.1f gain %.0f share %.4f total chi2 %.0f | own axis: K2 %.1f e %.3f axis %.1f gain +%.1f | masses %.2f %.2f'%(*x,g/sc,s,(c0-g)/sc,y[0],np.hypot(*y[2:]),np.degrees(np.arctan2(y[3],y[2]))%360,(h-g)/sc,*masses(a[2],x[0])),flush=True)
        X=np.array(P_.map(j2,range(28),1));e=np.hypot(X[:,2],X[:,3]);w=np.degrees(np.arctan2(X[:,3],X[:,2]))%360;f=.5**.5*0+1
        print('random halves of the dates: K2 %.1f +- %.1f, e %.3f +- %.3f, axis %.1f +- %.1f (spread of halves = error of the whole)'%(X[:,0].mean(),X[:,0].std(),e.mean(),e.std(),w.mean(),w.std()))
