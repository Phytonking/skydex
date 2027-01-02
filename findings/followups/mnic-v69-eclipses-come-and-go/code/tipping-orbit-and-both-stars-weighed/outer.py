"""Does the whole pair swing around a third star? Shift of the pair date by date, and a search over periods (each step solved with K1, K2 and the spectrum free)."""
from twin import *
def lin(F,x,dv=None):
    c,g,H=F.solve(*x,dv=dv,jac=True);return c,g,H
def dates(F,x):
    """shift of every date against the shared spectrum, iterated"""
    n=len(F.t);dv=np.zeros(n);x=np.array(x,float)
    for _ in range(8):
        c,g,H=lin(F,x,dv);R=H+np.diag(np.r_[np.full(n,1/60.**2),0,0]);d=np.linalg.solve(R,g-np.r_[dv/60**2,0,0]);dv=dv+np.clip(d[:n],-12,12);x=x+np.clip(d[n:],-8,8)
    cov=np.linalg.inv(R);return c,x,dv,np.sqrt(np.diag(cov))
def gains(c,g,H,t,PP):
    """best chi2 gain of a circular swing at each period, straight-line form around the plain solution"""
    n=len(t);o=[]
    for p in PP:
        a=2*np.pi*t/p;B=np.zeros((n+2,4));B[:n,0]=np.sin(a);B[:n,1]=np.cos(a);B[n,2]=B[n+1,3]=1;h=B.T@H@B;y=B.T@g;z=np.linalg.solve(h,y);o.append((y@z,np.hypot(*z[:2]),z[0],z[1]))
    return np.array(o)
def refine(F,p,x,q=(0,0),it=12):
    """full fit: K1, K2, sine and cosine part of the swing, period held"""
    n=len(F.t);a=2*np.pi*F.t/p;B=np.zeros((n+2,4));B[:n,0]=np.sin(a);B[:n,1]=np.cos(a);B[n,2]=B[n+1,3]=1;v=np.r_[q,x].astype(float)
    for _ in range(it):c,g,H=lin(F,v[2:],B[:n,:2]@v[:2]);d=np.linalg.solve(B.T@H@B,B.T@g);v=v+np.clip(d,-10,10)
    return F.solve(v[2],v[3],dv=B[:n,:2]@v[:2]),v,np.linalg.inv(B.T@H@B)
if __name__=='__main__':
    t,D=data();F=Twin(t,D);c0,x,e=F.best();print('no swing: chi2 %.1f'%c0,x)
    c,y,dv,er=dates(F,x);print('each date free: chi2 %.1f K %s'%(c,y.round(1)))
    dv=dv-np.average(dv,weights=er[:-2]**-2)
    for a,b,k in zip(t,dv,er):print('%9.2f %.3f %+6.1f +- %.1f'%(a,((a-T0)/P)%1,b,k))
    c,g,H=lin(F,x);PP=1/np.arange(1/1500.,1/20.,1/40000.);G=gains(c,g,H,t,PP);o=np.argsort(-G[:,0]);s=[]
    for i in o:
        if all(abs(1/PP[i]-1/PP[j])>1/3000 for j in s):s.append(i)
        if len(s)==12:break
    for i in s:r=refine(F,PP[i],x,G[i,2:4]);print('period %.1f quick gain %.1f swing %.1f | full gain %.1f swing %.1f K %s'%(PP[i],G[i,0],G[i,1],c0-r[0],np.hypot(*r[1][:2]),r[1][2:].round(1)))
