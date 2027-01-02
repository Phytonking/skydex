"""Shape of the orbit from the light alone (no speeds): star 1 is the one in front at the first eclipse."""
import sys,numpy as np,multiprocessing as mp
from scipy.optimize import least_squares
from duo import Star
IX=[0,1,2,3,6,7,8,9]
def star():
    s=Star('a',180.974,1324.7,.012,1.);s.Tall,s.Vall,s.Sall=s.T,s.V,s.S;s.T=s.T[:0];s.V=s.V[:0];s.S=s.S[:0];return s
def full(x,n):q=np.zeros(10+n);q[[0,1,2,3]]=x[:4];q[4]=30;q[5]=-71;q[6:10]=x[4:8];q[10:]=x[8:];return q
def run(seed):
    s=star();n=len(s.B);R=np.random.default_rng(seed);lo,hi=s.bounds();L=np.r_[lo[IX],lo[10:]];H=np.r_[hi[IX],hi[10:]]
    x=np.r_[180.974,1324.7,.18+R.normal(0,.03),-R.uniform(0,.45),R.uniform(.05,.2),R.uniform(.05,.2),R.uniform(0,.15),1.,np.full(n,R.uniform(.25,.75))]
    r=least_squares(lambda x:s.res(full(x,n)),np.clip(x,L+1e-6,H-1e-6),bounds=(L,H),x_scale=np.r_[.01,.1,.005,.03,.01,.01,.01,.05,np.full(n,.05)],max_nfev=70,diff_step=1e-5);return 2*r.cost,r.x
if __name__=='__main__':
    with mp.Pool(8) as po:R=sorted(po.map(run,range(40),chunksize=1),key=lambda a:a[0])
    s=star();n=len(s.B);print('nights',len(s.t),{x:len(i) for x,i in zip(s.B,s.ix)})
    for c,x in R[:10]:
        q=full(x,n);print('%.1f e %.3f w %.1f |'%(c,np.hypot(q[2],q[3]),np.degrees(np.arctan2(q[3],q[2]))),' '.join('%s %.5g'%(a,b) for a,b in zip(s.names,q) if a not in('K','g')),'| second %.2f closest %.1f'%(s.conj2(q),s.peri(q)),flush=True)
    np.savetxt('c_shape.csv',[np.r_[c,x] for c,x in R[:20]],delimiter=',')
