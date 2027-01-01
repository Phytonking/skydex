"""Direct fit of the three-star model: free spectrum of the pulsating star + two template stars with own light, own inner swing."""
from second import *
from scipy.optimize import minimize,least_squares
O=load();D=prep(O);t=np.array([o[0] for o in O])
class F3(Fit):
    def two(s,Va,Vb,Ta,Tb,eq=False):
        """two columns with free shares"""
        c=np.zeros((NG,2));U=np.zeros((2,2));y=np.zeros(2)
        for j,(X,Q,W,q,lw) in enumerate(s.P):
            u=np.column_stack([np.interp(lw-v[j]/C,*T)*W for v,T in((Va,Ta),(Vb,Tb))]);u-=Q@(Q.T@u);c+=X.T@u;U+=u.T@u;y+=u.T@q
        h=cho_solve(s.L,c);r=y-h.T@s.b;H=U-c.T@h;f=np.linalg.solve(H,r);return f,np.sqrt(np.diag(np.linalg.inv(H))*SC),r@f/SC
def inner(P,e,w,T,Ka,Kb,tt):
    x=kep(tt,P,e,w,T,1.);return Ka*x,-Kb*x
FC={}
def fitK(K1,orb=OR):
    k=(round(K1,2),orb['e'],orb['w'],orb['T'])
    if k not in FC:FC[k]=F3(D,t,K1,orb=orb)
    return FC[k]
def val(q,Ft,na='G2',nb='G2',ba=12,bb=12,full=False):
    P,Ka,Kb,T,h,k,K2,g=q;e=np.hypot(h,k)
    if e>.8:return 1e6
    a,b=inner(P,e,np.arctan2(k,h),T,Ka,Kb,t);c=-K2*Ft.w+g+GAM;f,ef,x=Ft.two(c+a,c+b,tpl(na,ba),tpl(nb,bb));return (f,ef,x) if full else -x
def opt(q,Ft,**k):
    b=None
    for _ in range(2):
        s=np.vstack([q]+[q+np.eye(8)[i]*d for i,d in enumerate([.0015,4,4,.15,.04,.04,4,3])]);r=minimize(val,q,args=(Ft,*k.values()),method='Nelder-Mead',options=dict(initial_simplex=s,maxfev=700,xatol=1e-4,fatol=.05));q=r.x
    return r
if __name__=='__main__':
    from multiprocessing import Pool
    import functools
    Ft=fitK(33.6);b=None
    f0=1/5.066
    # start: fine period and phase grid
    R=[]
    for P in np.arange(5.055,5.078,.0025):
        for T in np.arange(0,P,.3):R.append((val((P,74,74,T,0,0,28,0),Ft),P,T))
    R.sort();print(R[:3]);r=opt(np.array([R[0][1],74,74,R[0][2],0.001,0.001,28,0]),Ft);print('best',np.round(r.x,4),'gain',-r.fun,val(r.x,Ft,full=True),'base',Ft.c0/SC);np.save('best.npy',r.x)
