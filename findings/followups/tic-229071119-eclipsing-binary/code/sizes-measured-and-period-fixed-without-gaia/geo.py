"""Sizes, tilt and weights: shape of the four eclipses in the 200-second data together with the speeds (labels free). Two limb-darkened discs on the oval orbit. Only the 15% eclipse exists, so the ratio of the sizes is hardly fixed by it."""
import sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from rvd import load,res
D=load();xf=np.load('xf.npy');P=21.528937;Z=np.load('ecl.npz')
pts=np.concatenate([Z[k] for k in Z.files if k[0]=='p']);pts=pts[abs(pts[:,0])<.25]
B=np.arange(-.25,.2501,.005);i=np.digitize(pts[:,0],B);X=[];Y=[];E=[]
for b in range(1,len(B)):
    k=i==b
    if k.sum()>=6:X.append(pts[k,0].mean());Y.append(pts[k,1].mean());E.append(max(pts[k,1].std(ddof=1)/k.sum()**.5,1.5e-4))
X,Y,E=map(np.array,(X,Y,E));NR=40;rr=(np.arange(NR)+.5)/NR
def lost(d,Rb,Rf,u):
    r=rr*Rb;I=1-u*(1-np.sqrt(1-rr**2));c=(d[:,None]**2+r**2-Rf**2)/(2*np.maximum(d[:,None],1e-9)*r);return (np.arccos(np.clip(c,-1,1))/np.pi*I*r).sum(1)/(I*r).sum()
def tp(h,k,tc):
    """passage of the near point from the eclipse time (star 1 in front)"""
    e=np.hypot(h,k);w=np.arctan2(k,h);v=-np.pi/2-w;q=2*np.arctan2(np.sqrt(1-e)*np.sin(v/2),np.sqrt(1+e)*np.cos(v/2));return tc-(q-e*np.sin(q))/2/np.pi*P
def asini(p):e2=p[0]**2+p[1]**2;return (p[2]+p[3])*P*86400*np.sqrt(1-e2)/2/np.pi/695700
def curve(p,x=X):
    h,k,K1,K2,g,R1,R2,ci,J,u,dt,c=p;e=np.hypot(h,k);w=np.arctan2(k,h);a=asini(p)/np.sqrt(1-ci*ci);T=tp(h,k,dt);M=(2*np.pi*(x-T)/P+np.pi)%(2*np.pi)-np.pi;q=M+e*np.sin(M)
    for _ in range(12):q-=(q-e*np.sin(q)-M)/(1-e*np.cos(q))
    v=2*np.arctan2(np.sqrt(1+e)*np.sin(q/2),np.sqrt(1-e)*np.cos(q/2));r=a*(1-e*np.cos(q));d=r*np.sqrt(np.cos(v+w)**2+(np.sin(v+w)*ci)**2);L1,L2=R1**2,J*R2**2;return c*(1-L2*lost(d,R2,R1,u)/(L1+L2))
LO=np.array([-.5,-.7,40,40,-10,.3,.3,0,.6,.2,-.02,.99]);HI=np.array([.5,-.3,75,75,10,2.5,2.5,.25,1.1,.6,.02,1.01])
def lnp(p,jit=1.45):
    if (p<LO).any() or (p>HI).any():return -1e9
    q=p[6]/p[5]
    if not .7<q<1.1:return -1e9
    h,k=p[0],p[1];T=tp(h,k,1369.32075+p[10]);return -.5*((res([P,T,h,k,p[2],p[3],p[4]],D,True,jit)**2).sum()+(((Y-curve(p))/E)**2).sum())-.5*((p[9]-.4)/.1)**2
def chain(seed,n=2600,nw=40):
    g=np.random.default_rng(seed);b=None
    for _ in range(3):
        p0=np.array([xf[2],xf[3],xf[4],xf[5],xf[6],g.uniform(.8,1.3),g.uniform(.8,1.3),g.uniform(.03,.09),.97,.4,0,1.]);r=minimize(lambda p:-lnp(p),p0,method='Nelder-Mead',options=dict(maxiter=2500,maxfev=2500,adaptive=True))
        if b is None or r.fun<b.fun:b=r
    s=np.array([.005,.005,.4,.4,.2,.03,.03,.002,.02,.03,1e-4,1e-4]);W=b.x+s*g.normal(size=(nw,12));L=np.array([lnp(w) for w in W]);O=[]
    while (L<-1e8).any():
        for i in np.where(L<-1e8)[0]:W[i]=b.x+.5*s*g.normal(size=12);L[i]=lnp(W[i])
    for n_ in range(n):
        for h in(0,1):
            a=np.arange(nw)%2==h;o=np.where(~a)[0]
            for i in np.where(a)[0]:
                if g.random()<.5:z=(1+g.random())**2/2;c=W[g.choice(o)];q=c+z*(W[i]-c);ex=11*np.log(z)
                else:a1,a2=W[g.choice(o,2,replace=False)];q=W[i]+(.69 if g.random()<.9 else 1.)*(a1-a2)+1e-6*g.normal(size=12)*s;ex=0
                l=lnp(q)
                if np.log(g.random())<ex+l-L[i]:W[i],L[i]=q,l
        if n_>=n//3 and n_%8==0:O.append(np.c_[W,L])
    return np.concatenate(O)
def q(v):a,m,b=np.percentile(v,[15.87,50,84.13]);return '%.4f (+%.4f -%.4f)'%(m,b-m,m-a)
def derived(Z):
    h,k,K1,K2,g,R1,R2,ci,J,u,dt,c=Z[:,:12].T;s=np.sqrt(1-ci*ci);M=1.036149e-7*P*(K1+K2)**2*(1-h*h-k*k)**1.5;return M*K2/s**3,M*K1/s**3
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 2600
    with Pool(8) as p:H=p.starmap(chain,[(s,N) for s in range(8)])
    Z=np.concatenate(H);m=np.array([h.mean(0) for h in H]);print('points in the shape',len(X),'chains agree within (errors)',(m.std(0)/Z.std(0))[:12].round(2));np.save('chain.npy',Z[::5])
    b=Z[Z[:,12].argmax()][:12];print('best: shape misfit %.1f for %d points, speeds %.1f for 52'%((((Y-curve(b))/E)**2).sum(),len(X),(res([P,tp(b[0],b[1],1369.32075+b[10]),b[0],b[1],*b[2:5]],D,True,1.45)**2).sum()))
    for n,v in zip(('e cos w','e sin w','K1','K2','mean speed','R1','R2','cos tilt','surface brightness 2/1','limb darkening'),Z.T):print('%s %s'%(n,q(v)))
    M1,M2=derived(Z);ci=Z[:,7];print('tilt',q(np.degrees(np.arccos(ci))),'| weights',q(M1),q(M2),'| 1/sin^3 i - 1 in percent',q(100*((1-ci**2)**-1.5-1)),'| sum of sizes',q(Z[:,5]+Z[:,6]),'| size ratio',q(Z[:,6]/Z[:,5]),'| sqrt(R1^2+R2^2)',q(np.hypot(Z[:,5],Z[:,6])),'| ratio of weights',q(M2/M1))
    a=np.array([asini(z)/np.sqrt(1-z[7]**2) for z in Z[::20]]);e=np.hypot(Z[::20,0],Z[::20,1]);print('gap between the centres at the second line-up in units of the sum of sizes',q(a*(1+e)*Z[::20,7]/(Z[::20,5]+Z[::20,6])))
    t=np.linspace(-.2,.2,161);np.savetxt('c_line.csv',np.c_[t*24,curve(b,t)],delimiter=',',header='hours,light',comments='',fmt='%.5f');k=abs(X)<.2;np.savetxt('c_pts.csv',np.c_[X*24,Y][k],delimiter=',',header='hours,light',comments='',fmt='%.5f')
