"""Eclipse times and depths with the waves taken out (the waves are eclipsed with the hotter star), and the same without taking them out."""
import numpy as np,pickle,sys
from multiprocessing import Pool
import waves as W
from inecl import fit
from lc import P
from times import har,T0
K=np.load('K.npy')
def group(a):
    S,n,rad=a;D=[W.get(s,rad) for s in S];q,e,r,ok,c,g,(B,X,T,f)=fit(D,K[:n]);w=(X*g[:,None])@c[B.shape[1]:B.shape[1]+2*n]
    o=[];i=0
    for s,(t,y) in zip(S,D):
        k=slice(i,i+len(t));i+=len(t);o.append((s,rad,t,y,y-w[k]))
    return o
def timing(t,f,c=None):
    """one mean curve of 30 harmonics per sector; every eclipse gets its own shift, level, slope and depth"""
    ph=(t-T0)/P;A=np.c_[har(ph),W.trend(t)[:,1:]];c,r,ok,sd=W.solve(A,f);m=c[:61];x=np.linspace(-.12,.12,481);out=[]
    from scipy.optimize import minimize_scalar
    for h in(0,.5):
        f0=lambda d:((har(h+d+x)@m-har(h+d-x)@m)**2).sum();mid=minimize_scalar(f0,bounds=(-.02,.02),method='bounded').x*P*1440
        d=har(np.array([h+mid/P/1440]))@m;dep=1-d[0]/np.mean(har(np.array([h-.1,h+.1]))@m)
        E=np.unique(np.round(ph-h));R=[]
        for n in E:
            k=np.where((abs(ph-h-n)<.105)&ok)[0]
            if len(k)<.8*.21*P/np.median(np.diff(t)) or np.ptp(t[k])<.19*P:continue
            u=(t[k]-t[k].mean())/P;M=har(ph[k])@m;dM=-har(ph[k],True)@m/P/1440;X=np.c_[np.ones(len(k)),u,M,dM];q=np.linalg.lstsq(X,f[k],rcond=None)[0];rr=f[k]-X@q;R.append((T0+(n+h)*P,mid+q[3]/q[2],q[2]*dep,rr.std()*np.linalg.inv(X.T@X)[3,3]**.5))
        out.append((mid,dep,np.array(R)))
    return out,sd,m
if __name__=='__main__':
    J=[((91,92,93),11,1.5),((12,),6,1.5),((39,),6,1.5),((66,),6,1.5),((91,92,93),11,2.5),((12,),6,2.5),((39,),6,2.5),((66,),6,2.5)]
    with Pool(8) as p:G=[x for g in p.map(group,J,1) for x in g]
    O=[]
    for s,rad,t,y,z in sorted(G,key=lambda g:(g[1],g[0])):
        a,sa,_=timing(t,y);b,sb,m=timing(t,z);O.append((s,rad,t,z,b,m,a))
        print('sector %d ap %.1f left %.5f -> %.5f'%(s,rad,sa,sb),end='')
        for nm,A,B in(('main',a[0],b[0]),('second',a[1],b[1])):
            n=len(B[2]);print(' | %s: late %+.2f -> %+.2f +- %.2f min, scatter of single ones %.2f -> %.2f, light lost %.4f -> %.4f'%(nm,A[2][:,1].mean(),B[2][:,1].mean(),B[2][:,1].std(ddof=1)/n**.5,A[2][:,1].std(ddof=1),B[2][:,1].std(ddof=1),A[1],B[1]),end='')
        print(flush=True)
    pickle.dump(O,open('clean.pkl','wb'))
