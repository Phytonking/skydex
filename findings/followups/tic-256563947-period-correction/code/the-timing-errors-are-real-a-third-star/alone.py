"""Outer orbit of TIC 256563947: main eclipse times alone (light travel), and Gaia positions alone."""
import pickle,numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from outer import S as Sky,kepl,load,elements
O=pickle.load(open('ecl.pkl','rb'));BAD={19,86}
M=np.array([(r[2],r[3],np.hypot(r[4],.25),r[0],r[1]) for r in O[1.5,0] if r[0] not in BAD]);G=Sky(load('X','d/tic'));SG=.015
def tim(x,y=None,full=False):
    y=M[:,1] if y is None else y;B=np.c_[np.ones(len(M)),(M[:,0]-2600)/1000];
    if x is not None:B=np.c_[B,np.array(kepl(2*np.pi*(M[:,0]-x[2])/x[0],x[1])).T]
    w=1/M[:,2];z=np.linalg.lstsq(B*w[:,None],y*w,rcond=None)[0];r=(y-B@z)*w;return (r**2).sum() if not full else ((r**2).sum(),z,r/w)
def best(f):
    return min((minimize(lambda q:f(q) if 0<=q[0]<.92 else 1e9,[e,k],method='Nelder-Mead',options=dict(initial_simplex=[[e,k],[e+.1,k],[e,k+.06]],maxiter=300)) for e in(.1,.4,.75) for k in np.arange(0,1,.125)),key=lambda r:r.fun)
def one(P):
    a=best(lambda q:tim((P,q[0],2000+q[1]*P)));b=best(lambda q:G.lnl((P,q[0],2000+q[1]*P),SG));z=tim((P,a.x[0],2000+a.x[1]*P),full=True)[1];zz,r,w=G.lin((P,b.x[0],2000+b.x[1]*P),SG);el=elements(zz)
    c=best(lambda q:tim((P,q[0],2000+q[1]*P))+G.lnl((P,q[0],2000+q[1]*P),SG))
    return P,a.fun,a.x[0],2000+a.x[1]*P,np.hypot(z[2],z[3])*60/499.005,((r*w)**2).sum(),b.x[0],2000+b.x[1]*P,el[0]/zz[2],el[1],c.fun+G0-L0
z,r,w=G.lin(None,SG);G0=((r*w)**2).sum();L0=G.lnl(None,SG)
if __name__=='__main__':
    B=np.c_[np.ones(len(M)),(M[:,0]-2600)/1000];print('main eclipses %d: steady clock chi2 %.0f'%(len(M),tim(None)),end='')
    for d in(2,3,4):
        B=np.c_[B,((M[:,0]-2600)/1000)**d];w=1/M[:,2];q=np.linalg.lstsq(B*w[:,None],M[:,1]*w,rcond=None)[0];print(' | polynomial of degree %d: %.0f'%(d,(((M[:,1]-B@q)*w)**2).sum()),end='')
    print('\nGaia, straight path chi2 %.0f for %d'%(G0,len(G.y)))
    with Pool(8) as p:
        for r in p.imap(one,(500,600,700,800,900,1000,1100,1200,1300,1400,1500,1600,1800,2000,2300,2700,3200,4000,5500,8000)):print('P %5d | times chi2 %6.1f e %.2f Tp %.0f a sin i %.3f au | Gaia chi2 %6.1f e %.2f Tp %.0f light path %.3f au tilt %.0f | one clock for both %.1f'%r,flush=True)
