"""Full fits near 370 days: times alone, positions alone, both; do the two agree on shape, orientation and size? Redraws give the errors."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from both import J,G,Tim,L,elements,kepl
def side(z):
    """from the timing constants (delay = a*(cosE-e)+b*sqrt(1-e2)sinE, minutes): size a_AB sin i in au, direction w"""
    return np.hypot(z[3],z[4])*60/499.005,np.degrees(np.arctan2(z[3],z[4]))%360
def go(fn,x0s):
    o=None
    for q in x0s:
        q=np.array(q,float);n=len(q);r=minimize(fn,q,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([q,q+np.diag([4,.1,25,.01][:n])]),maxiter=1500,xatol=1e-4,fatol=1e-3))
        if o is None or r.fun<o.fun:o=r
    return o
st=[(370,e,2500+f*370,.05) for e in(.05,.25) for f in(0,.25,.5,.75)]
okk=lambda q:330<q[0]<410 and 0<=q[1]<.8
def ft(y):return go(lambda q:J.chi(q,y) if okk(q) else 1e9,[s[:3] for s in st])
def fa(y):return go(lambda q:G.lnl(q[:3],q[3],y) if okk(q) and q[3]>1e-4 else 1e9,st)
def fb(yt,ya,s=st):return go(lambda q:J.chi(q,yt)+G.lnl(q[:3],q[3],ya) if okk(q) and q[3]>1e-4 else 1e9,s)
def red(a):
    k,xb=a;rg=np.random.default_rng(k);c,zt,rt=J.chi(xb,full=True);za,ra,w=G.lin(xb[:3],xb[3]);yt=J.y-rt+rg.normal(size=len(rt))*J.e*max(1,(c/(len(rt)-8))**.5);ya=G.y-ra+rg.normal(size=len(ra))*np.hypot(G.e,xb[3])
    b=fb(yt,ya,[xb]).x;z1=J.chi(b,yt,True)[1];z2=G.lin(b[:3],b[3],ya)[0];return [*b[:3],z2[2],*elements(z2),*side(z1),z1[2]]
if __name__=='__main__':
    t=ft(None);c,z,r=J.chi(t.x,full=True);print('times alone     P %.1f e %.2f Tp %.0f chi2 %.1f for %d | a_AB sin i %.3f au w %.0f'%(*t.x,t.fun,len(J.y)-8,*side(z)))
    a=fa(None);z=G.lin(a.x[:3],a.x[3])[0];print('positions alone P %.1f e %.2f Tp %.0f extra scatter %.4f mas -2lnL %.1f | parallax %.4f pm %.3f %.3f | half axis %.3f mas i %.1f w %.1f node %.1f'%(*a.x,a.fun,z[2],z[3],z[4],*elements(z)))
    n=minimize(lambda q:G.lnl(None,abs(q[0])+1e-4),[.08],method='Nelder-Mead');z0=G.lin(None,abs(n.x[0]))[0];print('positions, no orbit: extra scatter %.4f -2lnL %.1f parallax %.4f'%(abs(n.x[0]),n.fun,z0[2]))
    b=fb(None,None);c,zt,rt=J.chi(b.x,full=True);za,ra,w=G.lin(b.x[:3],b.x[3]);el=elements(za);sd=side(zt);print('both            P %.1f e %.3f Tp %.1f extra scatter %.4f | times chi2 %.1f, positions %.1f | parallax %.4f half axis %.3f mas = %.3f au, i %.1f w %.1f node %.1f | times: a_AB sin i %.3f au w %.1f gap %.2f min'%(*b.x,c,b.fun-c,za[2],el[0],el[0]/za[2],*el[1:],*sd,zt[2]))
    print('leftover minutes',np.round(rt,2))
    with Pool(9) as p:B=np.array(p.map(red,[(k,b.x) for k in range(90)]))
    def cs(x,c0):return (x-c0+180)%360-180
    print('errors: P %.1f e %.3f parallax %.4f half axis %.4f i %.1f w(positions, mod 180) %.1f node %.1f | a_AB sin i %.3f w(times) %.1f gap %.2f'%(B[:,0].std(),B[:,1].std(),B[:,3].std(),B[:,4].std(),B[:,5].std(),np.std(((B[:,6]-el[2]+90)%180)-90),np.std(((B[:,7]-el[3]+90)%180)-90),B[:,8].std(),np.std(cs(B[:,9],sd[1])),B[:,10].std()))
    np.save('red.npy',B);np.save('best.npy',b.x)
