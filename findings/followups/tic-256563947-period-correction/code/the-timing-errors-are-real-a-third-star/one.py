"""One true outer orbit for Gaia positions and main eclipse times (light travel only). k = size on the sky / size in the times (1 = third star dark and nothing else shifts the eclipses).
Control: eclipse times replaced by those of random outer orbits with the same errors, or turned upside down."""
import sys
from alone import *
def parts(q,P,yt=None,full=False):
    e,f,w,ci,O,a,k=q;yt=M[:,1] if yt is None else yt;Tp=2000+f*P;X,Y=kepl(2*np.pi*(G.t-Tp)/P,e);cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    no=(cw*cO-sw*sO*ci)*X+(-sw*cO-cw*sO*ci)*Y;ea=(cw*sO+sw*cO*ci)*X+(-sw*sO+cw*cO*ci)*Y;A=G.X.copy();A[:,2]+=k*a*(ea*G.s+no*G.c);W=1/np.hypot(G.e,SG);z=np.linalg.lstsq(A*W[:,None],G.y*W,rcond=None)[0];r=(G.y-A@z)*W
    X,Y=kepl(2*np.pi*(M[:,0]-Tp)/P,e);d=a*np.sqrt(1-ci*ci)*499.005/60*(X*sw+Y*cw);B=np.c_[np.ones(len(M)),(M[:,0]-2600)/1000];v=1/M[:,2];u=np.linalg.lstsq(B*v[:,None],(yt-d)*v,rcond=None)[0];rt=(yt-d-B@u)*v;c=(r**2).sum(),(rt**2).sum();return sum(c) if not full else (*c,z,u,d)
def starts(P,yt):
    o=[]
    for e in(.3,.6,.8):
        for f in np.arange(0,1,.125):
            x=(P,e,2000+f*P);z=G.lin(x,SG)[0];el=elements(z);zt=tim(x,yt,True)[1];wt=np.arctan2(zt[2],zt[3]);a=min(6,np.hypot(zt[2],zt[3])*60/499.005)
            for p in(0,np.pi):
                wg=np.radians(el[2])+p
                for w in(wg,wt):o.append([e,f,w,np.cos(np.radians(el[1])),np.radians(el[3])+p,a,1.])
    return o
def solve(P,mode,yt=None,n=5,it=1800):
    """mode 1: k held at 1; 0: k free between 0 and 1"""
    st=sorted(starts(P,yt),key=lambda s:parts(s,P,yt))[:n];b=None
    def f(x):
        q=np.r_[x,1.] if mode else x
        return parts(q,P,yt) if 0<=q[0]<.93 and abs(q[3])<1 and q[5]>0 and 0<q[6]<=1 else 1e9
    for s in st:
        s=np.array(s[:6] if mode else [*s[:6],.9])
        for _ in range(3):
            d=np.array([-.07,.05,.3,.08,.15,s[5]*.15,-.15])[:len(s)];r=minimize(f,s,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([s,s+np.diag(d)]),maxiter=it//3,adaptive=True));s=r.x
        if b is None or r.fun<b.fun:b=r
    return b.fun,(np.r_[b.x,1.] if mode else b.x)
PS=(1900,2000,2150,2300,2700,3200,4000,6000)
def job(a):P,m=a;c,q=solve(P,m);p=parts(q,P,full=True);return P,m,c,p[0],p[1],p[2][2],*q
if __name__=='__main__':
    with Pool(8) as p:
        R=p.map(job,[(P,m) for m in(1,0) for P in PS],1)
    pickle.dump(R,open('one.pkl','wb'))
    for r in R:print('P %d %s total %.1f = Gaia %.1f + times %.1f | parallax %.3f e %.2f Tp %.0f w %.0f tilt %.0f node %.0f a %.2f au k %.2f'%(r[0],('light free','third dark')[r[1]],*r[2:6],r[6],2000+r[7]*r[0]-r[0]*round((2000+r[7]*r[0]-1700)/r[0]),np.degrees(r[8])%360,np.degrees(np.arccos(r[9])),np.degrees(r[10])%360,r[11],r[12]))
