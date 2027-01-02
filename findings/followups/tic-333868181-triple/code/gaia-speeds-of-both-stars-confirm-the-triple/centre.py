"""Speed of the pair's centre from Gaia's listed speeds of both stars: does it move as the third star requires?"""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
import nb;from speeds import G
from joint import Data
D=Data();Q=np.loadtxt('c_joint.csv',delimiter=',')
def centre(t):o,_,_=nb.run(Q[:3],nb.start(Q[:3],*Q[3:14]),t-Q[15],np.array([0]));return (Q[0]*o[:,11]+Q[1]*o[:,14])/(Q[0]+Q[1])*nb.AUD
t=D.tv;
def f(q,c,full=False):
    g=G(t,.22018,q[2]);m=q[3]+q[4]*c;V=np.c_[m+q[0]*g,m-q[1]*g];d=(D.v-V)/D.ve;e=(D.v-V[:,::-1])/D.ve[:,::1];k=(d**2).sum(1)<(e**2).sum(1);return (k,g,m) if full else np.where(k[:,None],d,e).ravel()
def fit(c,k=None):
    x=[53,48,.13,-32.7,1.]
    if k is None:return least_squares(f,x,args=(c,),x_scale=[1,1,.02,1,.3])
    return least_squares(lambda y:f(np.r_[y,k],c),x[:4],x_scale=[1,1,.02,1])
c=centre(t);a=fit(c);z=fit(c,0.);o=fit(c,1.);e=np.sqrt(np.diag(np.linalg.inv(a.jac.T@a.jac)))
print('14 clean visits, 28 speeds: centre still %.1f, moving as predicted %.1f, size free %.1f with size %.2f +- %.2f of the prediction'%(2*z.cost,2*o.cost,2*a.cost,a.x[4],e[4]),'KA KB esinw',a.x[:3].round(3),e[:3].round(3))
R=np.random.default_rng(1);y=np.array([2*z.cost-2*min((w:=fit(R.permutation(c))).cost,9e9) for _ in range(400)]);print('same predicted motion in shuffled order, 400 tries: gain median %.1f, 99%% %.1f, most %.1f; real %.1f'%(np.median(y),np.percentile(y,99),y.max(),2*z.cost-2*a.cost))
k,g,_=f(np.r_[o.x,1.],c,True);A=np.where(k,D.v[:,0],D.v[:,1]);B=np.where(k,D.v[:,1],D.v[:,0]);KA,KB=o.x[:2];m=(KB*A+KA*B)/(KA+KB);em=np.hypot(KB*D.ve[:,0],KA*D.ve[:,1])/(KA+KB)
p=pd.DataFrame(dict(year=(2000+(t+2457000-2451545)/365.25),speed=m,err=em,predicted=c+o.x[3]));print(p.round(2).to_string());p[['year','speed']].round(3).to_csv('c_cen.csv',index=False)
for lo,hi in((2014,2016),(2016,2018),(2018,2021)):q=p[(p.year>=lo)&(p.year<hi)];w=1/q.err**2;print('%d to %d: %d visits, centre %.2f +- %.2f, predicted %.2f'%(lo,hi,len(q),(w*q.speed).sum()/w.sum(),w.sum()**-.5,(w*q.predicted).sum()/w.sum()))
T=np.arange(-110,1860,15.);pd.DataFrame(dict(year=2000+(T+5455)/365.25,v=centre(T)+o.x[3])).round(3).to_csv('c_line.csv',index=False)
