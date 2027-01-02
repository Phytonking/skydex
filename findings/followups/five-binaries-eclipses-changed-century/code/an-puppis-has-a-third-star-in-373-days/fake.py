"""One-year fakes: best orbit of 330-410 d (half axis below 1 mas) for each neighbour; then the strict test of AN Pup's eclipse times against the neighbour's orbit instead of its own."""
import glob,numpy as np
from multiprocessing import Pool
from strict4 import *
L=sect('an')
def one(f):
    D=load(f.split('_')[-1][:-4],'d/ac');
    if len(D)<50:return None
    G=Sky(D);a=minimize(lambda q:G.lnl(None,abs(q[0])+1e-4),[.05],method='Nelder-Mead')
    def fn(q):
        if not(330<q[0]<410 and 0<=q[1]<.9 and q[3]>1e-4):return 1e9
        h=elements(G.lin(q[:3],q[3])[0])[0];return G.lnl(q[:3],q[3])+(1e3*(h-1) if h>1 else 0)
    b=min((minimize(fn,[P,e,2500+k*P,.03],method='Nelder-Mead',options=dict(maxiter=700)) for P in(345,365,385) for e in(.1,.4) for k in(0,.25,.5,.75)),key=lambda r:r.fun);x=b.x;z=G.lin(x[:3],x[3])[0];e=elements(z);c,k,s=size(L,shape(x,np.radians(e[2]),L[:,0]));return f.split('_')[-1][:-4],a.fun-b.fun,x[0],x[3],e[0],z[2],c,abs(k),abs(a.x[0])
if __name__=='__main__':
    with Pool(9) as p:R=[r for r in p.imap(one,sorted(glob.glob('d/ac/*.csv'))) if r]
    R.sort(key=lambda r:-r[1]);print(len(R),'neighbours, half axis below 1 mas; highest gains:')
    for r in R[:6]:print('  %s gain %.1f P %.1f extra scatter %.3f (before %.3f) half axis %.2f mas parallax %.2f -> AN Pup times chi2 %.0f size %.1f min'%(r[0],r[1],r[2],r[3],r[8],r[4],r[5],r[6],r[7]))
    c=np.array([r[6] for r in R]);print('gain median %.1f | AN Pup times against neighbour orbits: as good as its own (22.4) in %d of %d; best %.0f, median %.0f'%(np.median([r[1] for r in R]),(c<=22.4).sum(),len(c),c.min(),np.median(c)))
    G=Sky(load('X','d/an'))
    for P in(360.,365.25,368.,373.,378.,385.):
        b=min((minimize(lambda q:G.lnl((P,q[0],q[1]),q[2]) if 0<=q[0]<.9 and q[2]>1e-4 else 1e9,[e,2500+k*P,.02],method='Nelder-Mead',options=dict(maxiter=500)) for e in(.1,.4) for k in np.arange(0,1,.125)),key=lambda r:r.fun);x=(P,b.x[0],b.x[1]);z=G.lin(x,b.x[2])[0];e=elements(z);c,k,_=size(L,shape(x,np.radians(e[2]),L[:,0]));print('  AN Pup held at %.2f d: positions %+.1f above best, e %.2f half axis %.2f mas parallax %.2f; times chi2 %.0f'%(P,b.fun+645.3,x[1],e[0],z[2],c))
