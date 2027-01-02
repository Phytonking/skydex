"""One orbit for Gaia's single positions and the eclipse times of TIC 26692196. Shape and direction are shared; the light path (Gaia) and the path of the pair (times) may differ in size.
TESS points are close together and their noise is linked, so TESS misfits are divided by 4. Errors: eclipses drawn again with repeats, positions redrawn."""
import numpy as np
from multiprocessing import Pool
from rival import *
TN=np.isin(U,np.unique(NN[BN>=3]));CW=C*np.where(TN,.25,1.)[:,None]
def setup(seed):
    if seed==0:return CW,G.y
    r=np.random.default_rng(seed);w=r.poisson(1,len(T)).astype(float);w[TN]=r.poisson(1,TN.sum());x=GX;z,res,_=G.lin(x[:3],x[3]);return CW*w[:,None],G.y-res+r.normal(size=len(res))*np.hypot(G.e,x[3])
GX=None
def gaia(y=None):
    f=lambda q:1e9 if not(850<q[0]<1300 and 0<=q[1]<.9 and q[3]>1e-4) else G.lnl(q[:3],q[3],y);return min((minimize(f,[P_,e,2840+f0*1053,.1],method='Nelder-Mead',options=dict(initial_simplex=np.array([[P_,e,2840+f0*1053,.1]]*5)+np.vstack([np.zeros(4),np.diag([20,.1,60,.03])]),maxiter=900)) for P_ in(1053,) for e in(.3,.65) for f0 in(-.25,0,.25)),key=lambda r:r.fun)
GX=gaia().x
def tshape(x,w):X,Y=kepl(2*np.pi*(T-x[2])/x[0],x[1]);return X*np.sin(w)+Y*np.cos(w)
def both(a):
    seed,x0=a;Cx,y=setup(seed)
    def f(q,full=False):
        if not(850<q[0]<1300 and 0<=q[1]<.9 and q[3]>1e-4 and q[6]>0):return 1e9
        z=G.lin(q[:3],q[3],y)[0];w=np.radians(elements(z)[2])+np.pi;s=tshape(q,w);return G.lnl(q[:3],q[3],y)+mis(q[4]+q[5]*u+q[6]*s,Cx)
    b=None
    for s in x0:
        s=np.array(s,float);r=minimize(f,s,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([s,s+np.diag([12,.07,40,.02,1,1,2])]),maxiter=1500,adaptive=True));r=minimize(f,r.x,method='Nelder-Mead',options=dict(maxiter=900,adaptive=True))
        if b is None or r.fun<b.fun:b=r
    q=b.x;z=G.lin(q[:3],q[3],y)[0];e=elements(z);return [b.fun,*q,z[2],e[0]/z[2],e[1],np.degrees(np.radians(e[2])),G.lnl(q[:3],q[3],y)]
if __name__=='__main__':
    z=G.lin(GX[:3],GX[3])[0];e=elements(z);print('Gaia alone: P %.0f e %.2f Tp %.0f scatter %.2f mas | light path %.2f au tilt %.0f direction %.0f parallax %.3f, -2lnL %.1f, no orbit %.1f'%(*GX,e[0]/z[2],e[1],e[2],z[2],G.lnl(GX[:3],GX[3]),min(G.lnl(None,s) for s in np.arange(.05,1,.02))))
    for nm,Cx in(('all, TESS weighed down',CW),('ZTF only',C*(~TN)[:,None]),('TESS only',C*TN[:,None])):
        n0=free([],Cx).fun;a=free([delay(T)],Cx);r=[(P_,n0-free([*kepl(2*np.pi*T/P_,0.)],Cx).fun) for P_ in np.arange(300,2000,20)];r.sort(key=lambda v:-v[1]);print(nm,'| listed Gaia orbit: size %.2f gain %.1f | best circles'%(a.x[2],n0-a.fun),' '.join('%d d %.0f;'%v for v in r[:4]))
    st=[[GX[0],e_,GX[2],GX[3],-2,2.5,s] for e_ in(GX[1],.4) for s in(6.,9.)];b=both((0,st));print('both: P %.0f e %.2f Tp %.0f zero %.1f rate %.1f swing size %.1f min | parallax %.3f light path %.2f au tilt %.0f direction %.0f | -2lnL of Gaia %.1f'%(b[1],b[2],b[3],b[5],b[6],b[7],*b[8:13]),'| times gain %.1f'%(free([],CW).fun-(b[0]-b[12])),flush=True)
    with Pool(9) as p:R=np.array(p.map(both,[(k,[b[1:8]]) for k in range(1,64)],1))
    si=np.sin(np.radians(R[:,10]));A=R[:,7]*60/499.005/si;m=[]
    q=lambda v:'%.2f (%.2f to %.2f)'%tuple(np.percentile(v,[50,16,84]))
    print('redraws: P',q(R[:,1]),'e',q(R[:,2]),'path of the pair (au)',q(A),'light path (au)',q(R[:,9]),'ratio',q(A/R[:,9]))
    for M in(.8,1.,1.2):
        v=np.full(len(A),.5)
        for _ in range(300):v=(A**3/(R[:,1]/365.25)**2*(M+v)**2)**(1/3)
        ar=((M+v)*(R[:,1]/365.25)**2)**(1/3);print('pair %.1f suns: third star %s suns; its share of the light %s or %s'%(M,q(v),q(v/(M+v)-R[:,9]/ar),q(v/(M+v)+R[:,9]/ar)))
    np.save('red.npy',R)
