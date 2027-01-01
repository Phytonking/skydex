"""Which side of the wide orbit do Gaia's single speeds follow?  Swing K fitted along the published eclipse-time orbit (+ third star, - pair); shuffled dates.  And: does the published shape fit Gaia's positions?"""
import sys,numpy as np,importlib
w=importlib.import_module(sys.argv[1]);JA=float(sys.argv[2]);JV=float(sys.argv[3]);al=np.arange(w.NA);av=np.arange(w.NV);E_=w.ETV;t,v,s=w.V;W=1/np.hypot(s,JV)
for nm,P,e,om,T in [('eclipse-time orbit',E_['P'][0]/365.25,E_['e'][0],np.radians(E_['w'][0]),E_['T'][0])]+([('Gaia DR4 orbit',1293.518/365.25,.273,np.radians(163.916),-467.761/365.25)] if sys.argv[1]=='wide' else []):
    E=w.kepler(2*np.pi*((t-T)/P%1),e);n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));m=np.cos(n+om)+e*np.cos(om)
    def K(m):
        A=np.c_[np.ones(len(t)),m]*W[:,None];C=np.linalg.inv(A.T@A);p=C@(A.T@(v*W));c0=(((v-np.average(v,weights=W*W))*W)**2).sum();return p[1],C[1,1]**.5,c0-(((v*W)-A@p)**2).sum()
    k=K(m);rng=np.random.default_rng(3);z=np.array([K(m[rng.permutation(len(m))]) for _ in range(20000)]);print(nm,'K %.2f +- %.2f gain %.1f'%k,'| shuffled: same side and as good %.5f, scatter of K %.2f'%(np.mean((z[:,0]>0)&(z[:,2]>=k[2])),z[:,0].std()))
q0=[[np.log(E_['P'][0]/365.25),.35,T,O_,O,s*.8,3,7,E_['as_'][0]] for s in(1,-1) for T in(-1.5,-.5,.5,1.5) for O_ in(0,2,4) for O in(0,2,4)]
def best(e=None):
    f=lambda z:np.r_[z[0],e if e else z[1],z[2:]]
    r=min((w.least_squares(lambda z:np.concatenate(w.model(f(z),JA,JV,al,av,'a')),q,x_scale=w.XS,bounds=(w.LO,w.HI),max_nfev=100) for q in q0),key=lambda r:r.cost);return 2*r.cost,f(r.x)
a=best();b=best(E_['e'][0]);print('positions: free e %.3f chi2 %.1f | published e %.2f chi2 %.1f'%(a[1][1],a[0],E_['e'][0],b[0]))
