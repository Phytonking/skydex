"""Control: same model with the clock moved, and other periods; plus speeds measured in groups of dates for the plot."""
import numpy as np,rv as R,lines as L
from scipy.optimize import least_squares
from multiprocessing import Pool
def shp(P,T0): L.P,L.T0=P,T0; return L.shape(R.T,R.EC,R.ES)
def go(a):
    n,P,T0=a; s=shp(P,T0); return n,min(R.fit(np.r_[k,R.BEST[2:]],s,R.ALL,n=8)[0] for k in ((45.,50.),(15.,15.)))
def grp(idx):
    q=R.BEST
    def f(v):
        o=[]
        for i in idx:
            m=(1-q[6])*R.prof(R.W[i],v[0],q[3:6],q[7],q[9],q[10])+q[6]*R.prof(R.W[i],v[1],q[3:6],q[8],q[9],q[10]); w=1/R.E[i]; X=R.B[i]*(1-m)[:,None]*w[:,None]; y=R.Y[i]*w; o.append(y-X@np.linalg.lstsq(X,y,rcond=None)[0])
        return np.concatenate(o)
    s=R.S0[idx].mean(); r=least_squares(f,[q[2]+q[0]*s,q[2]-q[1]*s],loss='soft_l1',f_scale=3); C=np.linalg.inv(r.jac.T@r.jac); return s,len(idx),*r.x,*(np.sqrt(np.diag(C))*np.median(R.CH))
if __name__=='__main__':
    P=R.P; J=[('right clock',P,R.T0)]+[('moved by %.2f of a cycle'%f,P,R.T0+f*P) for f in np.arange(.1,.95,.1)]+[('half period',P/2,R.T0),('two thirds',P*2/3,R.T0),('double',2*P,R.T0),('period +1%',P*1.01,R.T0),('period -1%',P*.99,R.T0)]
    o=np.argsort(R.S0); G=np.array_split(o,9)
    with Pool(9) as p: A=p.map(go,J,chunksize=1); B=p.map(grp,G)
    for n,c in A: print('%-26s %.0f'%(n,c))
    for b in B: print('s %.2f dates %d star1 %.1f star2 %.1f +- %.1f %.1f'%b)
    np.savetxt('groups.csv',B,delimiter=',',header='shape,dates,v1,v2,e1,e2',comments='',fmt='%.4f')
    x=np.linspace(R.S0.min(),R.S0.max(),20); q=R.BEST
    b=np.array(B); w=lambda n,x,y:np.savetxt(n,np.c_[x,y],delimiter=',',header='x,y',comments='',fmt='%.3f')
    w('p_v1.csv',b[:,0],b[:,2]); w('p_v2.csv',b[:,0],b[:,3]); w('p_m1.csv',x,q[2]+q[0]*x); w('p_m2.csv',x,q[2]-q[1]*x)
