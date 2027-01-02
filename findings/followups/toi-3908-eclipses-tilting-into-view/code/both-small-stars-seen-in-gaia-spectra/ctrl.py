"""Attempts to break it: turned phases, other periods, the rival 1.468-day orbit, a pair at rest or moving with the bright star, made-up spectra."""
import pair
from pair import *
T_=tpl('M0',12)
def job(a):
    kind,x=a
    if kind=='period':
        per,ph=x;sn=np.sin(2*np.pi*((t-T0)/per-ph));best_=-9
        for K in(70,80,90):
            va,vb=G0-20.5*S3.W-K*sn,G0-20.5*S3.W+K*sn;best_=max(best_,pg(va,vb))
        return best_
def pg(va,vb):
    """equal light"""
    s=S3;k=np.arange(len(s.sel));U=lambda v:(lambda i,f:(((1-f)[:,None]*s.ZA[k,i]+f[:,None]*s.ZA[k,i+1]).sum(0),((1-f)*s.yA[k,i]+f*s.yA[k,i+1]).sum(),((1-f)*s.AA[k,i]+f*s.AA[k,i+1]).sum(),i,f))(*s.ix(v[s.sel]))
    z1,y1,a1,i,f=U(va);z2,y2,a2,m,h=U(vb);z=z1+z2;a=a1+a2+2*((1-f)*(1-h)*s.AB[k,i,m]+f*(1-h)*s.AB[k,i+1,m]+(1-f)*h*s.AB[k,i,m+1]+f*h*s.AB[k,i+1,m+1]).sum()-z@z;y=y1+y2;return np.sign(y)*y*y/a/SCL
S3=Three(25.5,T_,T_)
def simset(seed,only=False):
    """real leftovers on other dates with random signs; no pair (seed<0) or the pair planted at the predicted track"""
    rng=np.random.default_rng(abs(seed));p=rng.permutation(len(D));sg=rng.choice([-1,1],len(D));sn=np.sin(2*np.pi*(t-T0)/P);d=[]
    for j in range(len(D)):u=M[j]+sg[j]*R[p[j]][:len(M[j])] if len(R[p[j]])>=len(M[j]) else M[j]+sg[j]*np.resize(R[p[j]],len(M[j]));d.append(u+(0 if seed<0 else .09*(PU[0][j]+PU[1][j])))
    d=[y-D[j][2]@(D[j][2].T@y) for j,y in enumerate(d)];S3.data(d)
    if only:return
    Z=max((pg(G0-q*S3.W-K*sn,G0-q*S3.W+K*sn),K,q) for K in range(0,161,10) for q in range(-40,61,10));o=best(S3,(80,20,80,0,-18.2));return np.r_[Z,pg(G0-20.5*S3.W-78.5*sn,G0-20.5*S3.W+78.5*sn),o[1],o[2]]
def setup():
    global M,R,PU
    g0,q0,x0=best(S3,(82,20,82,0,-18.2));va,vb=vab(S3,q0);k=range(len(D));s=S3;W=lambda U,v:[(1-f)*U[j][:,i]+f*U[j][:,i+1] for j,(i,f) in enumerate(zip(*s.ix(v)))]
    uA,uB=W(s.UA,va),W(s.UB,vb);z=s.h-sum(solve_triangular(s.L,s.X[j].T@(x0[0]*uA[j]+x0[1]*uB[j]),lower=True) for j in k);g=solve_triangular(s.L.T,z,lower=False);M=[s.X[j]@g for j in k];R=[D[j][3]-M[j]-x0[0]*uA[j]-x0[1]*uB[j] for j in k]
    sn=np.sin(2*np.pi*(t-T0)/P);PU=(W(s.UA,G0-20.5*s.W-78.5*sn),W(s.UA,G0-20.5*s.W+78.5*sn));return g0,q0,x0
if __name__=='__main__':
    g0,q0,x0=setup();s=S3;sn=np.sin(2*np.pi*(t-T0)/P);print('all free: gain %.1f'%g0,'KA KP KB phase/100 g',q0.round(2),'light',x0.round(3))
    ga=best(s,(82,20,0,0,-18.2),two=False,free=(1,1,0,1,1));gb=best(s,(-82,20,0,0,-18.2),two=False,free=(1,1,0,1,1));print('one star only: A alone %.1f'%ga[0],ga[1][:2].round(1),'| B alone %.1f'%gb[0],gb[1][:2].round(1),'| both against one: +%.1f'%(g0-max(ga[0],gb[0])))
    for l,kp in(('pair at rest',0),('pair moves with the bright star',-25.5)):print(l,'worse by %.1f'%(g0-best(s,(82,kp,82,0,-18.2),free=(1,0,1,1,1))[0]))
    print('phase turned (half a turn is the same picture):',' '.join('%.2f:%.0f'%(x,pg(G0-20.5*s.W-82*np.sin(2*np.pi*((t-T0)/P-x)),G0-20.5*s.W+82*np.sin(2*np.pi*((t-T0)/P-x)))) for x in np.arange(0,.5,.05)))
    o=[]
    for x in np.arange(0,1,1/12):w=kep(t+x*P2,P2,E2,W2,TP2);o.append('%.2f:%.0f'%(x,pg(G0-20.5*w-82*sn,G0-20.5*w+82*sn)))
    print('248-day orbit of the pair turned:',' '.join(o))
    h=np.sin(2*np.pi*(t-T0)/1.4680789);r=max((best(s,(k,20,0,ph,-18.2),two=False,free=(1,1,0,0,1))[0],k) for k in(60,100,140) for ph in(0,))
    def one(x):return s.fit(G0-20.5*s.W-x*h)[0]*np.sign(s.fit(G0-20.5*s.W-x*h)[1][0])
    print('rival: one star on a 1.468-day orbit: best gain %.1f at swing %d'%max((one(x),x) for x in range(-200,201,5)))
    with Pool(5) as p:
        pr=np.random.default_rng(1).uniform(1.2,8,500);z=np.array(p.map(job,[('period',(x,y)) for x,y in zip(pr,np.random.default_rng(2).uniform(0,.5,500))],10));print('500 random periods (1.2 to 8 d) and phases: highest gain %.1f, 99%% %.1f'%(z.max(),np.percentile(z,99)),flush=True)
        for l,sd in(('no pair',-1),('pair planted at the predicted track, 9% each',1)):
            r=np.array(p.map(simset,[sd*i for i in range(1,31)],1));print('made-up spectra, %s (30): best of the map median %.1f highest %.1f lowest %.1f | at the predicted track median %.1f highest %.1f | free fit KA %.1f +- %.1f KP %.1f +- %.1f KB %.1f +- %.1f light %.3f +- %.3f %.3f +- %.3f'%(l,np.median(r[:,0]),r[:,0].max(),r[:,0].min(),np.median(r[:,3]),r[:,3].max(),np.median(r[:,4]),r[:,4].std(),np.median(r[:,5]),r[:,5].std(),np.median(r[:,6]),r[:,6].std(),r[:,9].mean(),r[:,9].std(),r[:,10].mean(),r[:,10].std()),flush=True)
