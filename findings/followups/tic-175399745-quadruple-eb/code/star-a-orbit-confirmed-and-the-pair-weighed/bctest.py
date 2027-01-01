"""Controls for the B+C fit: each star left out, halves, wrong eclipse phase, templates, redrawn spectra, made-up spectra from other templates, and a fit in which Ba and C share one free spectrum."""
import bc
from bc import *
from scipy.linalg import cho_factor,cho_solve
SC=16035.7/(NP-90);T=[tpl('F9',15),tpl('G8',15),tpl('F9',8)];x0=np.load('bc.npy')
LG=np.arange(np.log(8478.),np.log(8692.),9/C);NG=len(LG)
def rows(lw,v):x=(lw-v/C-LG[0])/(LG[1]-LG[0]);i=np.clip(np.floor(x).astype(int),0,NG-2);return i,np.clip(x-i,0,1)
def free(a):
    """Ba and C: one free common spectrum (C weaker by r); Bb: template at swing K2"""
    data,r,K2s,names=a;V=vel(x0);M=np.zeros((NG,NG));b=np.zeros(NG);P=[]
    for j,(lw,W,Q,q) in enumerate(data):
        X=np.zeros((len(lw),NG));k=np.arange(len(lw))
        for v,w in((V[0][j],1.),(V[2][j],r)):i,f=rows(lw,v);X[k,i]+=w*(1-f);X[k,i+1]+=w*f
        X*=W[:,None];X-=Q@(Q.T@X);M+=X.T@X;b+=X.T@q;P.append((X,Q,W,q,lw))
    d2=np.diff(np.eye(NG),2,axis=0);M+=600*d2.T@d2+np.eye(NG);L=cho_factor(M);o=[]
    for n in names:
        for K2 in K2s:
            x=x0.copy();x[1]=K2;v=vel(x)[1];c=np.zeros(NG);uu=uy=0;tt=tpl(n,15)
            for j,(X,Q,W,q,lw) in enumerate(P):u=np.interp(lw-v[j]/C,*tt)*W;u=u-Q@(Q.T@u);c+=X.T@u;uu+=u@u;uy+=u@q
            h=cho_solve(L,c);m=uy-h@b;d=uu-c@h;o.append((n,K2,m/d,np.sqrt(SC/d),m*m/d/SC))
    return o
def fake(a):
    s,fb,names=a;rng=np.random.default_rng(700+s);V=vel(x0);Tr=[tpl(names[0],15),tpl('K3',15),tpl(names[1],8)];st=[.43,fb,.37];N=[]
    for j,(lw,W,Q,q) in enumerate(D):u=sum(k*np.interp(lw-v[j]/C,*z) for k,v,z in zip(st,V,Tr))*W+rng.normal(size=len(lw))*SC**.5;N.append((lw,W,Q,u-Q@(Q.T@u)))
    return N
def fitfake(a):
    old=D[:];D[:]=fake(a)
    try:r=go((x0+np.random.default_rng(a[0]).normal(size=5)*3,T,None,(),{}));r2=go((x0,[T[0],T[2]],None,(1,),{})) if 0 else None;s=solve(vel(r[1]),T)[1]
    finally:D[:]=old
    return np.r_[r[1],s]
def two(a):
    idx,fix,x=a;f=lambda z:solve([vel(z)[i] for i in idx],[T[i] for i in idx])[0]
    fr=[i for i in range(5) if i not in fix]
    def g(z):y=x.copy();y[fr]+=z*XS[fr];return f(y)
    r=minimize(g,np.zeros(len(fr)),method='BFGS');y=x.copy();y[fr]+=r.x*XS[fr];return r.fun,y
def mass(K1,K2,i=90.):q=1.03615e-7*(K1+K2)**2*P0/np.sin(np.radians(i))**3;return q*K2,q*K1
if __name__=='__main__':
    n=len(D);i=np.arange(n);rng=np.random.default_rng(4)
    with Pool(9) as p:
        c0,a0,ea,_=solve(vel(x0),T,full=True);print('best',np.round(x0,2),'strengths',np.round(a0,3),'+-',np.round(ea*SC**.5,3),'scaled chi2 %.1f'%(c0/SC))
        for l,r in zip(('no Bb','no C','no Ba'),p.map(two,[((0,2),(1,),x0),((0,1),(3,4),x0),((1,2),(0,),x0)])):print(l,'worse by %.1f'%((r[0]-c0)/SC),np.round(r[1],1))
        print('shift s fixed:',' '.join('%d:%.0f'%(s,(r[0]-c0)/SC) for s,r in zip(range(-60,121,20),p.map(go,[(np.r_[x0[:4],float(s)],T,None,(4,),{}) for s in range(-60,121,20)]))))
        R=p.map(go,[(x0,T,None,(),dict(c=np.cos(np.radians(psi-a)))) for a in range(0,360,20)]);print('assumed direction of C:',' '.join('%d:%.0f(s %.0f)'%(a,(r[0]-c0)/SC,r[1][4]) for a,r in zip(range(0,360,20),R)))
        print('eclipse phase moved:',' '.join('%.1f:%.0f'%(d,(min(r[0] for r in R)-c0)/SC) for d,R in ((d,p.map(go,[(np.r_[k,k*1.4,x0[2:]],T,None,(),dict(ph=phi+d)) for k in(20.,60.)])) for d in np.arange(0,1,.1))))
        J=[(x0,T,i[i%2==0],(),{}),(x0,T,i[i%2==1],(),{}),(x0,T,i[~isC],(),{}),(x0,T,i[~((t>477)&(t<479.5))],(),{})]+[(x0,[tpl(a,ba),tpl(b,15),tpl(c,8)],None,(),{}) for a,b,c,ba in(('F7','G8','F9',15),('G2','G8','G2',15),('F9','K3','F9',15),('F9','G2','G2',15),('F9','G8','F9',25),('F9','G8','F9',8),('G2','K3','F9',15))]
        for l,j,r in zip(('odd','even','B windows only','without the 477-479 run','F7 G8 F9','G2 G8 G2','F9 K3 F9','F9 G2 G2','b 25','b 8','G2 K3 F9'),J,p.map(go,J,chunksize=1)):print('%-26s'%l,np.round(r[1],1),'strengths',np.round(solve(vel(r[1]),j[1],j[2])[1],3),'masses',np.round(mass(*r[1][:2]),3),'scaled chi2 %.1f'%(r[0]/SC))
        R=p.map(go,[(x0,T,np.sort(rng.integers(0,n,n)),(),{}) for _ in range(200)],chunksize=4);B=np.array([np.r_[r[1],mass(*r[1][:2])] for r in R])
        for l,z in zip('K1 K2 gB gC s MBa MBb'.split(),B.T):print('redrawn',l,np.round(np.percentile(z,[2.5,16,50,84,97.5]),3))
        print('redrawn gB-gC',np.round(np.percentile(B[:,2]-B[:,3],[16,50,84]),2))
        Z=np.array(p.map(fitfake,[(s,.045,('G2','F7')) for s in range(27)]));print('made-up (planted',np.round(x0,1),'.43 .045 .37) got',np.round(np.median(Z,0),3),'scatter',np.round(Z.std(0),3))
        K=list(np.arange(-200,201,10.));A=[(D,r,K,('G8','K3')) for r in(.75,.88,1.)]+[(fake((s,f,nm)),.88,K,('K3',)) for s,(f,nm) in enumerate([(0.,('G2','F7'))]*6+[(0.,('F9','F9'))]*6+[(.045,('G2','F7'))]*6)]
        Q=p.map(free,A,chunksize=1)
        for a,o in zip(A[:3],Q[:3]):
            for nm in('G8','K3'):
                z=[q for q in o if q[0]==nm];b=max(z,key=lambda q:q[4]);print('free spectrum, C/Ba',a[1],nm,'best K2 %.0f strength %.3f+-%.3f gain %.1f |'%b[1:],' '.join('%d:%.0f%s'%(q[1],q[4],'-' if q[2]<0 else '') for q in z))
        for l,k in(('no Bb, other templates',Q[3:9]),('no Bb',Q[9:15]),('Bb 4.5%',Q[15:])):print('made-up',l,[('%d'%b[1],'%.3f'%b[2],'%.1f'%b[4]) for b in (max((q for q in o if q[2]>0),key=lambda q:q[4]) for o in k)])
