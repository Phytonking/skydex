"""paper | fixed | forecast | simulate | filters"""
from fits import *
np.set_printoptions(suppress=True)
def best(rows_,n=4000):
    sets['x']=rows_; B=go('x',n=n)[2]; return [min((s for s in B if sense(s)==w),key=lambda s:s['chi2'],default=None) for w in 'NS']
def show(t,b,n): 
    for s,w in zip(b,('prograde','retrograde')):
        if s: print(f"{t}; {w}: mass {s['M']:.3f} +- {s['eM']:.3f}, chi2 {s['chi2']:.1f} for {2*n-7}, P {s['P']:.4f}, a {s['a']:.0f}, e {s['e']:.3f}")
K=[('2017-10-03',-165,153,8,15),('2017-10-11',-258,-405,7,5),('2017-10-18',130,-365,2,3),('2017-12-05',-15,-448,6,2)]
Kiss=OLD+[(d,x,y,np.diag([a*a,b*b])) for d,x,y,a,b in K]; KissL=OLD+[(d,x,y,np.diag([max(a,7)**2,max(b,7)**2])) for d,x,y,a,b in K]
def fixed(D,b,M): # refit with the mass held
    def full(q): P=q[0]; a=(M*1e21*G*(P*DAY)**2/4/np.pi**2)**(1/3)/1e4; return np.array([P,a,*q[1:]])
    return min((least_squares(lambda q:D.res(full(q)),np.r_[b[0],b[2:]]+np.random.default_rng(i).normal(0,[.003,.03,.03,.05,.05,.1])*(i>0),x_scale=[1e-3,.01,.01,.02,.02,.03]) for i in range(12)),key=lambda r:r.cost)
def sim(a):
    k,M=a; rng=np.random.default_rng(k); b=B0.copy(); b[1]=(M*1e21*G*(b[0]*DAY)**2/4/np.pi**2)**(1/3)/1e4; d=Data(OLD+A); f=np.einsum('nij,nj->ni',d.B,track(b,d.t))
    L=[np.linalg.cholesky(r[3]*INF) for r in OLD+A]; d.y=f+np.array([l@rng.normal(size=2) for l in L]); r=d.solve(b+rng.normal(0,[.001,.05,.01,.01,.02,.02,.05])); return mass(r.x),2*r.cost
d=Data(OLD+A); N,S=best(OLD+A); B0=N['p']; INF=N['chi2']/11
if __name__=='__main__':
    n=len(OLD+A)
    print('main residuals (mas), prograde:'); q=np.einsum('nij,nj->ni',d.B,track(B0,d.t))-d.y; 
    with open('residuals.csv','w') as o:
        o.write('date,east,north,chi2\n'); z=d.res(B0).reshape(-1,2)
        for dd,a,c in zip(d.d,q,z): print(' ',dd,np.round(a,1),'chi2 %.1f'%(c@c)); o.write(f"{dd},{a[0]:.1f},{a[1]:.1f},{c@c:.2f}\n")
    print('errors inflated by',round(INF**.5,2),'-> mass error',round(N['eM']*INF**.5,3))
    show('paper places, paper errors',best(Kiss),6); show('paper places, errors at least 7 mas',best(KissL),6)
    for M in (1.75,1.85,1.95,2.05,2.11,2.14):
        r=fixed(d,B0,M); print('mass held at',M,'chi2 %.1f'%(2*r.cost))
    # forecast: orbits from 2009, 2010 and 2017 only, carried to my 2019 places
    for t,R0 in (('my 2017 places',OLD+A[:4]),('paper 2017 places',KissL)):
        for s in best(R0):
            if s is None: continue
            D2=Data(A[4:]); q=np.einsum('nij,nj->ni',D2.B,track(s['p'],D2.t))-D2.y; 
            J=np.array([(np.einsum('nij,nj->ni',D2.B,track(s['p']+h,D2.t))-np.einsum('nij,nj->ni',D2.B,track(s['p']-h,D2.t)))/2e-4 for h in np.eye(7)*1e-4]); r=Data(R0).solve(s['p']); V=np.linalg.inv(r.jac.T@r.jac); e=[np.sqrt(np.trace(J[:,i].T@V@J[:,i])) for i in range(3)]
            print('forecast from',t,sense(s),'mass %.2f'%s['M'],'miss 2019 (mas)',np.round(np.hypot(*q.T)),'forecast error',np.round(e))
    with Pool(9) as p:
        for M in (1.75,2.14):
            m=np.array(p.map(sim,[(k,M) for k in range(450)],chunksize=10)); g=m[:,1]/INF<40; print('simulated true mass',M,': recovered median %.3f scatter %.3f max %.3f min %.3f; runs kept %d of 450'%(np.median(m[g,0]),m[g,0].std(),m[g,0].max(),m[g,0].min(),g.sum()))
    # filters: distance from Gonggong in each
    vv={x[0:2]:x for x in va}; 
    try: pf=pickle.load(open('d/plantf.pkl','rb'))
    except FileNotFoundError: pf=None
    c2=0
    for v in D:
        a,b=vv['F350LP only',v],vv['F606W/F814W only',v]; u=main[v][2]/np.hypot(*main[v][2]); ra,rb=a[2]@u,b[2]@u; sa,sb=[np.sqrt(np.mean([x[5]**2 for x in pf if x[0]==v and x[1]==w])) for w in 'WN'] if pf else (np.sqrt(u@a[4]@u),np.sqrt(u@b[4]@u)); z=(ra-rb)/np.hypot(sa,sb); c2+=z*z; print(' ',D[v],'distance F350LP %.0f +- %.0f, other %.0f +- %.0f, diff %.0f (%.1f sigma)'%(ra,sa,rb,sb,ra-rb,z))
    print('chi2 of equal distances %.1f for 7'%c2)
