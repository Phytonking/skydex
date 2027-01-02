"""Do the 1.04-day eclipses come early and late with the 512-day orbit? Delay = start + period error + size x shape given by the Gaia positions (size 1 = moving as the third body must; shape from redraws of the Gaia orbit). Size 0: not on that orbit."""
import pickle,numpy as np
from scipy.optimize import minimize
from outer import S,kepl,elements
from ap import load
T,y,E,F0,c=pickle.load(open('short.pkl','rb'));E=np.hypot(E,1.)
s=S(load('X','d/qx'))
def shape(t,x,w,i):
    """distance along the line of sight of the light centre (the pair side), in units of its half axis; + = farther"""
    a,b=kepl(2*np.pi*(t-x[2])/x[0],x[1]);w=np.radians(w);return np.sin(np.radians(i))*(a*np.sin(w)+b*np.cos(w))
def fit(h):
    A=np.c_[np.ones(len(T)),(T-2700)/1000,h];W=1/E;z=np.linalg.lstsq(A*W[:,None],y*W,rcond=None)[0];C=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]));return z,C[2,2]**.5,(((y-A@z)*W)**2).sum()
B=np.c_[np.ones(len(T)),(T-2700)/1000];z0=np.linalg.lstsq(B/E[:,None],y/E,rcond=None)[0];print('steady clock: chi2 %.1f for %d times, leftover %.1f min rms'%((((y-B@z0)/E)**2).sum(),len(T),(y-B@z0).std()),'period %.6f d'%((1/F0)*(1+z0[1]/1440/1000)))
x,_=s.best(511.);z,r,w=s.lin(x[:3],x[3]);el=elements(z);h=shape(T,x[:3],el[2],el[1])
M=18.;m=7.5;at=((M+m)*(x[0]/365.25)**2)**(1/3);a3=at*M/(M+m)*499.005/60;a1=at*m/(M+m)*499.005/60;print('expected: 1.04-day pair as the third body +-%.1f min, in the 6-day pair +-%.1f min'%(a3,a1))
rng=np.random.default_rng(2);q=[]
for k in range(40):
    Y=s.y-r+rng.normal(size=len(r))*np.hypot(s.e,x[3]);f=lambda q:1e9 if not(0<=q[1]<.93 and q[3]>1e-4) else s.lnl(q[:3],q[3],Y);v=minimize(f,x,method='Nelder-Mead',options=dict(initial_simplex=np.array([x,x+[6,0,0,0],x+[0,.05,0,0],x+[0,0,15,0],x+[0,0,0,.01]]),maxiter=400)).x;zz=s.lin(v[:3],v[3],Y)[0];el2=elements(zz);hh=shape(T,v[:3],el2[2],el2[1]);hh*=np.sign(np.corrcoef(hh,h)[0,1]);q.append(fit(hh)[0][2])
zz,er,c2=fit(h);print('size found %.2f +- %.2f min (spread over redraws of the orbit %.2f); chi2 %.1f. Sign of the sky orbit is open, so + and - both count'%(zz[2],er,np.std(q),c2))
for A in(a3,a1):
    b=min((((y-k*A*h-B@np.linalg.lstsq(B/E[:,None],(y-k*A*h)/E,rcond=None)[0])/E)**2).sum() for k in(1,-1));print('forced to +-%.1f min: chi2 %.1f'%(A,b))
print('at the sectors: shape',np.round(h,2),'leftover',np.round(y-B@z0,1))
