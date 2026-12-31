"""Line model with looser assumptions: each star has its own strength for each of the 3 lines; and tests on parts of the data."""
import numpy as np,rv as R
from scipy.optimize import least_squares
from multiprocessing import Pool
q=R.BEST
def res(p,idx,ln):
    o=[]
    for i in idx:
        m=R.prof(R.W[i],p[2]+p[0]*R.S0[i],p[3:6],p[9],p[11],p[12])+R.prof(R.W[i],p[2]-p[1]*R.S0[i],p[6:9],p[10],p[11],p[12]); w=1/R.E[i]
        if ln is not None: w=w*(np.abs(R.W[i]-R.LN[ln])<14)
        X=R.B[i]*(1-m)[:,None]*w[:,None]; y=R.Y[i]*w; o.append(y-X@np.linalg.lstsq(X,y,rcond=None)[0])
    return np.concatenate(o)
def go(a):
    tag,idx,ln,k=a; p0=np.r_[k,q[2],q[3:6]*(1-q[6]),q[3:6]*q[6],q[7],q[8],q[9],q[10]]; r=least_squares(res,p0,args=(idx,ln),x_scale=np.r_[2,2,2,[.05]*6,3,3,.1,20],bounds=(np.r_[0,0,-60,[0]*6,4,4,0,15],np.r_[150,150,60,[2]*6,60,60,.9,400]),loss='soft_l1',f_scale=3,max_nfev=25); return tag,2*r.cost,r.x
a=R.ALL; J=[]
for tag,idx,ln in (('all',a,None),('even dates',a[::2],None),('odd dates',a[1::2],None),('line 8500 only',a,0),('line 8544 only',a,1),('line 8664 only',a,2),('large shifts only',a[np.abs(R.S0)>.6],None),('before eclipse side s>0',a[R.S0>0],None),('s<0',a[R.S0<0],None)):
    for k in ((45,50),(50,42)): J.append((tag,idx,ln,k))
if __name__=='__main__':
    with Pool(3) as p: O=p.map(go,J,chunksize=1)
    for t,c,x in O: print('%-24s %.1f'%(t,c),np.round(x,2))
