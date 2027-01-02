"""One eclipse clock for eight TESS sectors: free symmetric shape, main and second eclipse, period, zero, offset of the second; then a shift per sector."""
import numpy as np
from scipy.optimize import least_squares,minimize
S=(10,11,36,37,38,63,64,90);EXP={10:1800,11:1800,36:600,37:600,38:600}
D={s:np.load(f'd/s{s}.npy') for s in S}
def shape(x,w,k,p):  # x days from middle
    return np.exp(-(np.abs(x/w)**k))
def smooth(x,w,k,s):
    h=EXP.get(s,200)/86400;return np.mean([shape(x+h*u,w,k,0) for u in(-.4,-.2,0,.2,.4)],0)
BIN={}
for s in S:
    t,z,e=D[s].T;h=EXP.get(s,200)/86400
    if h<.005: # bins of three readings
        n=len(t)//3*3;T=t[:n].reshape(-1,3);g=np.ptp(T,axis=1)<.01;t,z,e=T.mean(1)[g],z[:n].reshape(-1,3).mean(1)[g],e[:n].reshape(-1,3).mean(1)[g]/3**.5
    BIN[s]=(t,z,e)
T0=2300.  # reference
def model(q,s,t,sh=0,sh2=0):
    P,a,d,w,k,w2=q[:6];i=S.index(s);A,B=q[6+i],q[14];x=t-T0-a-sh;x1=x-P*np.round(x/P);y=x-d-sh2;y1=y-P*np.round(y/P)-0
    return -A*(smooth(x1,w,k,s)+B*smooth(y1,w2,k,s))
def near(s,t,P=4.238316,m=3762.1097):
    ph=((t-m)/P+.25)%.5-.25;return abs(ph)<.045
U={s:tuple(a[near(s,BIN[s][0])] for a in BIN[s]) for s in S}
def res(q,only=None):
    return np.concatenate([np.clip((z-model(q,s,t))/e,-5,5) for s,(t,z,e) in U.items() if only is None or s in only])
def solve(x0=None,only=None):
    if x0 is None:
        P=4.238316;a=(3762.1097-T0)%P;x0=np.r_[P,a,P/2,.05,2.2,.05,[36]*8,.25]
    return least_squares(res,x0,args=(only,),x_scale=np.r_[1e-5,1e-3,1e-3,.01,.3,.01,[1]*8,.02],method='trf')
if __name__=='__main__':
    r=solve();q=r.x;c=2*r.cost/(len(r.fun)-len(q));E=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))*max(c,1));np.save('fit.npy',q)
    print('readings near eclipses',len(r.fun),'misfit per reading %.2f'%c);print('period %.7f +- %.7f d; main eclipse BTJD %.5f +- %.5f'%(q[0],E[0],T0+q[1],E[1]));print('second eclipse after %.5f +- %.5f d = %.5f of the period (half way would be 0.5): %.1f +- %.1f min from half way'%(q[2],E[2],q[2]/q[0],(q[2]-q[0]/2)*1440,E[2]*1440));print('light lost (e/s) per sector',dict(zip(S,q[6:14].round(1))),'+-',E[6:14].round(1).max(),'second/main %.3f +- %.3f'%(q[14],E[14]),'width',q[3].round(4),q[5].round(4),'steepness',q[4].round(2))
    def one(s,second):
        t,z,e=U[s];f=lambda v:np.clip((z-model(q,s,t,*( (v,-v) if not second else (0,v))))/e,-5,5)
        g=np.arange(-40,40.1,.5)/1440;m=np.array([(f(v)**2).sum() for v in g]);i=m.argmin();k=max(1,min(len(g)-2,i));p=np.polyfit(g[k-1:k+2],m[k-1:k+2],2);b=-p[1]/2/p[0];return b*1440,p[0]**-.5*1440*c**.5
    for s in S:
        a=one(s,0);b=one(s,1);print('sector',s,'main %+.1f +- %.1f min | second %+.1f +- %.1f min'%(*a,*b))
    # twice and half the period: odd and even
    for nm,lab in((1,'main'),(0,'second')):
        V=[[],[]]
        for s in S:
            t,z,e=U[s];x=t-T0-q[1]-(0 if nm else q[2]);n=np.round(x/q[0]);d=abs(x-n*q[0])<.03
            for j in(0,1):
                k=d&(n%2==j);V[j]+=list(zip(z[k],e[k]))
        o=[]
        for v in V:v=np.array(v);w=v[:,1]**-2;o.append(((v[:,0]*w).sum()/w.sum(),w.sum()**-.5,len(v)))
        print(lab,'eclipse, even and odd turns: light lost',' and '.join('%.2f +- %.2f'%(-a[0],a[1]) for a in o))
