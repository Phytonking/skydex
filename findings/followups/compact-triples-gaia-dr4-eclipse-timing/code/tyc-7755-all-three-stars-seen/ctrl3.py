"""Blind phases, and made-up spectra: the real leftovers dealt to other dates with random signs, plus C, A and B planted or not."""
from three import *
TA,TB=tpl('F7',40),tpl('G2',40);X0=(104,15.5,137,0,-41)
def setup():
    global s,M,R,q0,x0,uA,uB,g1
    s=Three(30,TA,TB);g1=best(s,X0,two=False,free=(1,1,0,1,1));g0,q0,x0=best(s,X0)
    va,vb=vab(s,q0);i,f=s.ix(va);m,h=s.ix(vb);k=range(len(D));uA=[(1-f[j])*s.UA[j][:,i[j]]+f[j]*s.UA[j][:,i[j]+1] for j in k];uB=[(1-h[j])*s.UB[j][:,m[j]]+h[j]*s.UB[j][:,m[j]+1] for j in k]
    z=s.h-x0[0]*sum(solve_triangular(s.L,s.X[j].T@uA[j],lower=True) for j in k)-x0[1]*sum(solve_triangular(s.L,s.X[j].T@uB[j],lower=True) for j in k);g=solve_triangular(s.L.T,z,lower=False)
    M=[s.X[j]@g for j in k];R=[D[j][3]-M[j]-x0[0]*uA[j]-x0[1]*uB[j] for j in k];return g0
def sim(a):
    seed,KP,lb=a;rng=np.random.default_rng(seed);p=rng.permutation(len(D));sg=rng.choice([-1,1],len(D));q=q0.copy();q[1]=KP;va,vb=vab(s,q);i,f=s.ix(va);m,h=s.ix(vb);d=[]
    for j in range(len(D)):Q=D[j][2];u=M[j]+x0[0]*((1-f[j])*s.UA[j][:,i[j]]+f[j]*s.UA[j][:,i[j]+1])+lb*((1-h[j])*s.UB[j][:,m[j]]+h[j]*s.UB[j][:,m[j]+1])+sg[j]*R[p[j]];d.append(u-Q@(Q.T@u))
    s.data(d);o=best(s,X0,two=False,free=(1,1,0,1,1));w=max((best(s,(o[1][0],o[1][1],kb,o[1][3],o[1][4])) for kb in(80,110,140,170)),key=lambda r:r[0]);r=best(s,(104,0,w[1][2],0,-41),free=(1,0,1,1,1));return np.r_[w[1],w[2],w[0]-o[0],w[0]-r[0]]
if __name__=='__main__':
    g0=setup();print('real: gain with A %.0f, with A and B %.0f; B adds %.1f; best'%(g1[0],g0,g0-g1[0]),q0.round(2),'shares',x0.round(3))
    r=best(s,(104,0,137,0,-41),free=(1,0,1,1,1));print('pair at rest (KP 0): worse by %.1f'%(g0-r[0]));r=best(s,(104,-30,137,0,-41),free=(1,0,1,1,1));print('pair moves with C: worse by %.1f'%(g0-r[0]))
    sn=np.sin(2*np.pi*(t-T0)/P);va,vb=vab(s,q0);ga=s.fit(va)[0];gg=q0[4]-q0[1]*W_
    print('B alone turned in phase (A fixed):',' '.join('%.2f:%+.0f'%(x,np.sign(s.fit(va,gg+q0[2]*np.sin(2*np.pi*((t-T0)/P-x)))[1][1])*(s.fit(va,gg+q0[2]*np.sin(2*np.pi*((t-T0)/P-x)))[0]-ga)) for x in np.arange(0,1,1/16)))
    print('B swing (A fixed):',' '.join('%d:%+.0f'%(k,np.sign(s.fit(va,gg+k*sn)[1][1])*(s.fit(va,gg+k*sn)[0]-ga)) for k in range(-240,241,20)))
    print('A turned in phase:',' '.join('%.2f:%+.0f'%(x,np.sign(s.fit(gg-q0[0]*np.sin(2*np.pi*((t-T0)/P-x)))[1][0])*s.fit(gg-q0[0]*np.sin(2*np.pi*((t-T0)/P-x)))[0]) for x in np.arange(0,1,1/12)))
    o=[]
    for x in np.arange(0,1,1/12):
        w=kep(t+x*P2,P2,E2,W2,TP2);o.append((x,max(s.fit(q0[4]+d-k*w-q0[0]*sn)[0] for k in range(0,41,4) for d in(-6,-3,0,3,6))))
    print('283-day orbit of the pair turned in phase (A only, size 0 to 40):',' '.join('%.2f:%.0f'%v for v in o),flush=True)
    N=45
    with Pool(5) as p:
        for l,a in(('no B planted',(q0[1],0.)),('A and B, KP as found',(q0[1],x0[1])),('A and B, pair at rest',(0.,x0[1]))):
            r=np.array(p.map(sim,[(i,*a) for i in range(N)],1));print('%-24s B adds: median %.1f, highest %.1f, lowest %.1f | moving pair beats rest: median %.0f highest %.0f lowest %.0f | KA %.1f +- %.1f KP %.1f +- %.1f KB %.0f +- %.0f shares %.3f +- %.3f, %.3f +- %.3f'%(l,np.median(r[:,7]),r[:,7].max(),r[:,7].min(),np.median(r[:,8]),r[:,8].max(),r[:,8].min(),r[:,0].mean(),r[:,0].std(),r[:,1].mean(),r[:,1].std(),np.median(r[:,2]),r[:,2].std(),r[:,5].mean(),r[:,5].std(),r[:,6].mean(),r[:,6].std()),flush=True)
