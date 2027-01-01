"""Speed of each star, measured in groups of dates with a similar expected speed, the other two stars held at the model"""
import numpy as np,rv3 as R
from scipy.optimize import least_squares
from multiprocessing import Pool
p=np.load('d/one.npy'); p[11]=min(p[11],30); V=R.vel(p,R.VZ)
def go(a):
    s,idx=a
    def f(x):
        v=[u.copy() for u in V]; v[s]=v[s]+x[0]; o=[]
        for i in idx: w=1/R.E[i]; X=R.B[i]*(1-R.model(p,i,v))[:,None]*w[:,None]; y=R.Y[i]*w; o.append(y-X@np.linalg.lstsq(X,y,rcond=None)[0])
        return np.concatenate(o)
    r=min((least_squares(f,[x],loss='soft_l1',f_scale=3,x_scale=5,diff_step=.02) for x in (-15.,1.,15.)),key=lambda r:r.cost); e=np.median(R.CH)/np.sqrt((r.jac**2).sum()); m=V[s][idx].mean(); return s,m,m+r.x[0],e
if __name__=='__main__':
    J=[(s,g) for s,n in ((0,18),(1,7),(2,6)) for g in np.array_split(np.argsort(V[s]),n)]
    with Pool(9) as q: O=q.map(go,J,chunksize=1)
    for s in range(3):
        a=np.array([o[1:] for o in O if o[0]==s]); np.savetxt('p_%s.csv'%'abc'[s],a[:,:2],delimiter=',',header='x,y',comments='',fmt='%.2f'); print('star','ABC'[s],'| expected, measured, error:',' '.join('%.0f %.0f+-%.0f;'%tuple(x) for x in a),'slope %.2f'%np.polyfit(a[:,0],a[:,1],1)[0])
    np.savetxt('p_line.csv',[(-110,-110),(60,60)],delimiter=',',header='x,y',comments='',fmt='%.0f')
