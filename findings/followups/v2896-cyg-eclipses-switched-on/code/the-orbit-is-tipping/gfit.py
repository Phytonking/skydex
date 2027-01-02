"""Gaia 2014-2020: same two stars, tilt (or extra light) changing evenly with time. Sizes and light shares of the stars from TESS."""
from tilt import *
from gph import load
def gmod(q,pt,t,mode,u=.3):
    r1,r2,J=pt[:3];x=(t-1683.68896)/1.7065734;yr=(t-1000)/365.25
    sh=q[2]/1e3+q[3]/1e3*yr;h=(x-sh+.5)%1-.5;inc=q[0]+(q[1]*yr if mode=='tilt' else 0);l=q[4]+(q[1]*yr if mode=='light' else 0)
    ci=np.cos(np.radians(inc*np.ones(len(t))));z=np.sqrt(np.sin(2*np.pi*h)**2+(ci*np.cos(2*np.pi*h))**2);f=np.ones(len(t));n=abs(h)<.25;f[n]-=(1-J)*cover(z[n],r1,r2,u);f[~n]-=J*cover(z[~n],r2,r1,u);return f*(1-l)+l,h
def fit(pt,mode,g,sj=.006,fix=None,x0=None):
    t,y,e=g.T;y=y/np.median(y);w=1/np.hypot(e/np.median(g[:,1]),sj)
    def f(q):
        if fix is not None:q=q.copy();q[1]=fix
        m,h=gmod(q,pt,t,mode);X=2*np.pi*h;B=np.c_[np.ones(len(t)),np.cos(X),np.sin(X),np.cos(2*X),np.sin(2*X)]*m[:,None];c=np.linalg.lstsq(B*w[:,None],y*w,rcond=None)[0];return (y-B@c)*w
    r=min((least_squares(f,[i,(0 if fix is None else fix),0,0,.2],bounds=([60,-3 if mode=='tilt' else -.2,-20,-5,-.3],[90,3 if mode=='tilt' else .2,20,5,.6]),x_scale=[1,.1,1,.1,.05],loss='soft_l1',f_scale=2.) for i in(78,82,86)),key=lambda r:r.cost);return r,f(r.x)
if __name__=='__main__':
    R={(a[0],a[1],a[2],a[3]):p for a,c,p in pickle.load(open('tilt.pkl','rb'))};g=load()
    for lab,k in(('main',('tilt',1,.3,2.5)),('without the common part taken out',('tilt',0,.3,2.5)),('3.5 px',('tilt',1,.3,3.5))):
        pt=R[k]
        for b in('g','bp','rp'):
            gg=load(b)
            if lab!='main' and b!='g':continue
            r,z=fit(pt,'tilt',gg);r0,_=fit(pt,'tilt',gg,fix=0.);rl,_=fit(pt,'light',gg);print(lab,b,'n',len(gg),'| tilt at BTJD 1000 %.2f deg, change %+.3f deg/yr, clock %+.0f s %+.0f s/yr, extra light %.3f, scatter %.4f'%(r.x[0],r.x[1],r.x[2]*147.448,r.x[3]*147.448,r.x[4],1.48*np.median(abs(z))*.006),'| no change worse by %.1f'%(2*r0.cost-2*r.cost),'| extra light instead: %.1f, %+.4f/yr'%(2*rl.cost-2*r.cost,rl.x[1]))
    pt=R[('tilt',1,.3,2.5)];rng=np.random.default_rng(0);B=[]
    for i in range(60):
        r,_=fit(pt,'tilt',g[rng.integers(len(g),size=len(g))]);B.append(r.x)
    B=np.array(B);print('redrawn passes (60): tilt %.2f +- %.2f, change %+.3f +- %.3f deg/yr, >= 0 in %d; clock drift %+.0f +- %.0f s/yr'%(B[:,0].mean(),B[:,0].std(),B[:,1].mean(),B[:,1].std(),(B[:,1]>=0).sum(),B[:,3].mean()*147.4,B[:,3].std()*147.4))
