"""Made-up spectra: Gaia's own leftovers dealt out to other dates with random signs, plus the giant, plus a planted faint star (or none)."""
from fit import *
def setup():
    global L,T,TF,R,M,GM
    L=prep(D);T=Tab(tpl('F5',25),L);b,pos=best(T,f3,X0,ST);v=vA(pos[0],pos[1],pos[2]/100,G0+pos[3]);z,A,y=T.at(v);amp=T.gain(v)[1]
    g=solve_triangular(T.L.T,T.h-amp*z,lower=False);M=[X@g for X in T.X];R=[L[j][3]-M[j]-amp*(lambda u:u-L[j][2]@(L[j][2].T@u))(np.interp(L[j][0]-v[j]/C,*tpl('F5',25))*L[j][1]) for j in range(len(L))]
def sim(a):
    seed,KA,KP,n,amp=a;rng=np.random.default_rng(seed);p=rng.permutation(len(L));s=rng.choice([-1,1],len(L));q=[];v=vA(KA,KP);Tp=tpl(n,25)
    for j in range(len(L)):lw,W,Q,_=L[j];u=M[j]+s[j]*R[p[j]]+(amp*np.interp(lw-v[j]/C,*Tp)*W if amp else 0);q.append(u-Q@(Q.T@u))
    T.data(q);Z=T.map(np.arange(-112,113,16.),np.arange(-48,49,12.));i,k=np.unravel_index(Z.argmax(),Z.shape);r=best(T,f3,[np.arange(-112,113,16.)[i],np.arange(-48,49,12.)[k],0,0],ST);r0=best(T,lambda s,q:f3(s,[q[0],0,q[1],q[2]]),[r[1][0],0,0],[6,3,3]);return r[0],r[1],r[0]-r0[0]
if __name__=='__main__':
    setup()
    with Pool(5) as p:
        for lab,a in(('no faint star',(0,0,'F5',0)),('pair at rest (KP=0)',(48,0,'F5',.06)),('linked, KP=24.8',(48,24.8,'F5',.06)),('linked, KP=24.8, other star type (F2) planted',(48,24.8,'F2',.06)),('KP=18.8',(48,18.8,'F5',.06))):
            r=p.map(sim,[(i,*a) for i in range(40)],1);g=np.array([x[0] for x in r]);X=np.array([x[1] for x in r]);d=np.array([x[2] for x in r]);print(lab,'| gain median %.0f highest %.0f'%(np.median(g),g.max()),'| KA %.1f +- %.1f KP %.1f +- %.1f (lowest %.1f highest %.1f)'%(X[:,0].mean(),X[:,0].std(),X[:,1].mean(),X[:,1].std(),X[:,1].min(),X[:,1].max()),'| gain of a moving pair over one at rest: median %.0f highest %.0f'%(np.median(d),d.max()),flush=True)
