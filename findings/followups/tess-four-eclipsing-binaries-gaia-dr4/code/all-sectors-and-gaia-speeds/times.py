"""Time of every main eclipse of the two long-period stars with one common shape, then the best clock."""
import sys,warnings,numpy as np
from scipy.optimize import least_squares
from lc import cat
warnings.filterwarnings('ignore')
SET={'a':(65.8255,3847.1216,.095,.215),'d':(22.6948,3860.7024,.055,.03),}
EXP=lambda s:1800 if s<27 else 600 if s<56 else 200
def shape(x,w,k,ex):return np.mean([np.exp(-np.abs((x+ex/86400*u)/w)**k) for u in(-.4,-.2,0,.2,.4)],0)
def pieces(n):
    P,T,w,d=SET[n];o=[]
    for s,t,f in cat(n):
        k=np.round((t-T)/P)
        for j in sorted(set(k)):
            x=t-T-j*P;q=abs(x)<.55
            if (abs(x)<.25).sum()<6 or q.sum()<15:continue
            dt=np.median(np.diff(t))
            if dt<.004:
                m=q.sum()//3*3;X=x[q][:m].reshape(-1,3).mean(1);Y=f[q][:m].reshape(-1,3).mean(1)
            else:X,Y=x[q],f[q]
            Y=Y/np.median(Y);e=1.48*np.median(abs(np.diff(Y)))/2**.5;o.append((s,int(j),X,Y,max(e,3e-4)))
    return o
def fit(n):
    L=pieces(n);P,T,w,d=SET[n]
    # start times: middle of the deepest part
    t0=[]
    for s,j,X,Y,e in L:
        g=np.arange(-.25,.26,.005);c=[np.sum((Y-1+d*shape(X-a,w,2.5,EXP(s)))**2) for a in g];t0.append(g[int(np.argmin(c))])
    m=len(L)
    def mod(p,i):
        s,j,X,Y,e=L[i];return (1-p[2]*shape(X-p[3+i],p[0],p[1],EXP(s)))
    def res(p):
        o=[]
        for i,(s,j,X,Y,e) in enumerate(L):
            M=mod(p,i);A=np.c_[M,M*X,M*X*X];c=np.linalg.lstsq(A,Y,rcond=None)[0];o.append(np.clip((Y-A@c)/e,-6,6))
        return np.concatenate(o)
    r=least_squares(res,np.r_[w,2.5,d,t0],x_scale=np.r_[.01,.3,.01,[.002]*m]);c2=2*r.cost/(len(r.fun)-len(r.x));E=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))*max(c2,1))
    return L,r.x,E,c2
if __name__=='__main__':
    for n in SET:
        L,p,E,c2=fit(n);P,T,_,_=SET[n];print(n,'shape: half width %.4f d, steepness %.2f, depth %.4f +- %.4f, misfit %.2f'%(p[0],p[1],p[2],E[2],c2))
        j=np.array([l[1] for l in L]);x=p[3:];e=np.hypot(E[3:],.0003);g=(e<.01)&(abs(x)<.3);tt=T+j*P+x
        for l,a,b,ok in zip(L,tt,e,g):print('   sector %d turn %d middle %.4f +- %.4f %s'%(l[0],l[1],a,b,'' if ok else 'not used'))
        A=np.c_[np.ones(g.sum()),j[g]];w=1/e[g];C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]));q=C@((A*w[:,None]).T@(tt[g]*w));r=tt[g]-A@q;print('   clock: %.5f +- %.5f + N x %.6f +- %.6f; misfit %.1f for %d; left over (min):'%(q[0],C[0,0]**.5,q[1],C[1,1]**.5,((r*w)**2).sum(),g.sum()-2),' '.join('%d:%+.1f+-%.1f'%(a,b*1440,c*1440) for a,b,c in zip(j[g],r,e[g])))
