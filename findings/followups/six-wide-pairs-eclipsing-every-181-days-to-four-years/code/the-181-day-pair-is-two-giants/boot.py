"""Errors and controls of the two speed swings."""
import numpy as np,multiprocessing as mp
from sb2 import *
import sb2
q0=shapes()[0];G0=geo(q0,t);b0=fitall(G0,x0=(25.8,36.3,.53));l0=b0.x
def mass(K1,K2,q):P=q[0];e=np.hypot(q[2],q[3]);si=np.sqrt(1-q[8]**2);f=1.0361e-7*(K1+K2)**2*P*(1-e*e)**1.5/si**3;m1,m2=f*K2,f*K1;a=((m1+m2)*(P/365.25)**2)**(1/3)*215.03;return m1,m2,a,a*q[6],a*q[7]
def job(a):
    kind,i=a;R=np.random.default_rng(1000*kind+i);N=len(t)
    if kind==0:       # visits drawn again, one of the light solutions
        q=shapes()[R.integers(20)];G=geo(q,t);sel=np.bincount(R.integers(0,N,N),minlength=N).astype(float);r=fitall(G,x0=(26,36,.53),sel=sel);return kind,*r.x,0,*mass(r.x[0],r.x[1],q)
    if kind==1:       # invented spectra from the best fit
        T=solve(l0[0]*G0,-l0[1]*G0,l0[2])[1];F=((1-l0[2])*ph(l0[0]*G0)+l0[2]*ph(-l0[1]*G0))*T+np.sqrt(s2/2/W)[:,None]*(R.normal(size=F0.shape)+1j*R.normal(size=F0.shape));r=fitall(G0,F,x0=(30,30,.5));return kind,*r.x,0,*mass(r.x[0],r.x[1],q0)
    if kind==2:       # orbit at wrong dates
        G=geo(q0,t+i*q0[0]/40);r=min([fitall(G,x0=x) for x in((26,36,.5),(-26,-36,.5),(36,26,.5))],key=lambda r:r.fun);return kind,*r.x,c1/s2-r.fun,0,0,0,0,0
    G=geo(q0,t[R.permutation(N)]);r=min([fitall(G,x0=x) for x in((26,36,.5),(-26,-36,.5),(36,26,.5))],key=lambda r:r.fun);return kind,*r.x,c1/s2-r.fun,0,0,0,0,0
if __name__=='__main__':
    print('best: K1 %.1f K2 %.1f share %.2f gain %.1f'%(*l0,c1/s2-b0.fun));print('masses, distance, radii (suns)',np.round(mass(l0[0],l0[1],q0),2))
    r=fitall(G0,x0=(26,36,.5),two=True);print('own spectrum for each star: K1 %.1f K2 %.1f'%(r.x[0],r.x[1]))
    for e_,w_ in((.25,-45),(.35,-60)):q=q0.copy();q[2]=.178;q[3]=-np.sqrt(e_**2-.178**2);r=fitall(geo(q,t),x0=(26,36,.5));print('eccentricity %.2f: K1 %.1f K2 %.1f gain %.1f'%(e_,r.x[0],r.x[1],c1/s2-r.fun))
    with mp.Pool(8) as po:R=np.array(po.map(job,[(0,i) for i in range(300)]+[(1,i) for i in range(150)]+[(2,i) for i in range(1,40)]+[(3,i) for i in range(100)],chunksize=4))
    pc=lambda a:'%.2f (%.2f to %.2f)'%tuple(np.percentile(a,[50,16,84]))
    for k,nm in((0,'visits drawn again'),(1,'invented, true %.1f %.1f %.2f'%tuple(l0))):
        x=R[R[:,0]==k];print(nm,'K1',pc(x[:,1]),'K2',pc(x[:,2]),'share',pc(x[:,3]),'K1/K2',pc(x[:,1]/x[:,2]));print('   M1',pc(x[:,5]),'M2',pc(x[:,6]),'a',pc(x[:,7]),'R1',pc(x[:,8]),'R2',pc(x[:,9]),'K1+K2',pc(x[:,1]+x[:,2]),'M1+M2',pc(x[:,5]+x[:,6]))
    for k,nm in((2,'wrong dates'),(3,'dates shuffled')):x=R[R[:,0]==k];print(nm,len(x),'gain median %.1f max %.1f'%(np.median(x[:,4]),x[:,4].max()))
    x=R[R[:,0]==2];i=np.argsort(-x[:,4])[:6];n=np.flatnonzero(R[:,0]==2)
    print('best wrong dates: days off, K1, K2, gain');
    for m in i:print('  %.1f d  %.1f %.1f  %.1f'%((m+1)*q0[0]/40,x[m,1],x[m,2],x[m,4]))
