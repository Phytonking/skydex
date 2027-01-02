"""TIC 453098720: eclipse times and depths per sector from 2018 on, and the period of the spots."""
import warnings,numpy as np
from scipy.optimize import least_squares
from lc import cat
from times import EXP
warnings.filterwarnings('ignore')
P,T=3.37983,3838.0088
def shp(x,w,k,ex):return np.mean([np.exp(-np.abs((x+ex/86400*u)/w)**k) for u in(-.4,-.2,0,.2,.4)],0)
def ev():
    o=[]
    for s,t,f in cat('c'):
        k=np.round((t-T)/P)
        for j in sorted(set(k)):
            x=t-T-j*P;q=abs(x)<.25
            if q.sum()<15 or (x[q]<-.1).sum()<4 or (x[q]>.1).sum()<4 or (abs(x)<.06).sum()<3:continue
            X,Y=x[q],f[q]/np.median(f[q])
            if EXP(s)==200:m=len(X)//3*3;X=X[:m].reshape(-1,3).mean(1);Y=Y[:m].reshape(-1,3).mean(1)
            o.append((s,int(j),X,Y))
    return o
def solve(E,w,k):
    R=[]
    for s,j,X,Y in E:
        def res(p):
            M=1-p[1]*shp(X-p[0],w,k,EXP(s));A=np.c_[M,M*X,M*X**2];c=np.linalg.lstsq(A,Y,rcond=None)[0];return Y-A@c
        r=least_squares(res,[0,.133],x_scale=[.002,.005]);sd=(2*r.cost/max(len(X)-6,1))**.5;C=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac)))*sd;R.append((s,j,r.x[0],C[0],r.x[1],C[1],sd))
    return np.array(R)
if __name__=='__main__':
    E=ev();best=min(((np.median(solve(E[::6],w,k)[:,6]),w,k) for w in(.03,.035,.04,.045,.05) for k in(1.4,1.7,2,2.4)));print('events',len(E),'shape',best)
    R=solve(E,*best[1:]);g=(R[:,3]<.004)&(abs(R[:,2])<.1);R=R[g];e=np.hypot(R[:,3],.0005);A=np.c_[np.ones(len(R)),R[:,1]];tt=T+R[:,1]*P+R[:,2]
    for _ in range(4):
        W=1/e;C=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]));p=C@((A*W[:,None]).T@(tt*W));r=tt-A@p;c2=np.mean((r*W)**2);h=abs(r*W)<5*max(c2,1)**.5;A,tt,e,R=A[h],tt[h],e[h],R[h]
    W=1/e;r=tt-A@p;print('used',len(R),'clock %.5f +- %.5f + N x %.7f +- %.7f, scatter %.2f min, misfit per point %.2f'%(p[0],C[0,0]**.5,p[1],C[1,1]**.5,1440*r.std(),np.mean((r*W)**2)))
    o=open('c_times.csv','w');o.write('year,minutes\n')
    for s in sorted(set(R[:,0])):
        k=R[:,0]==s;w=1/e[k]**2;m=(r[k]*w).sum()/w.sum();er=max(w.sum()**-.5,r[k].std()/max(k.sum()-1,1)**.5);d=R[k,4];print('S%d n%d %+.2f+-%.2f min, depth %.4f (scatter %.4f)'%(s,k.sum(),m*1440,er*1440,np.median(d),d.std()),end=' | ');o.write('%.3f,%.2f\n'%(2014.9377+np.mean(tt[k])/365.25,m*1440))
    print();np.save('c_ev.npy',np.c_[R,r])
    B=np.c_[A,A[:,1]**2];C=np.linalg.inv((B*W[:,None]).T@(B*W[:,None]));q=C@((B*W[:,None]).T@(tt*W));print('curved clock: %.2f sigma'%(q[2]/C[2,2]**.5/max(np.mean((r*W)**2),1)**.5))
    # second eclipse and spot period
    D=[];
    for s,t,f in cat('c'):
        x=((t-p[0])/p[1]+.25)%1-.25;k=abs(x)>.03;b=8*max(1,int(200/EXP(s)*2));D.append((s,t,f,x))
    from astropy.timeseries import LombScargle
    for s,t,f,x in D:
        k=(abs(x)>.03)&(abs(x-.5)>.03)
        if k.sum()<300:continue
        fr=np.arange(.2,.45,.0005);q=LombScargle(t[k],f[k],nterms=1).power(fr);l=LombScargle(t[k],f[k]);a=l.model_parameters(fr[q.argmax()]);print('S%d spots %.2f d, half swing %.2f%%'%(s,1/fr[q.argmax()],100*np.hypot(a[1],a[2])),end=' | ')
    print()
