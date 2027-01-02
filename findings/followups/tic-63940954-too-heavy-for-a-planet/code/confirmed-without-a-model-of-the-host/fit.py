"""Shape of the dips with the orbit from the speeds: size ratio, density of the host, gravity of the companion, weights without star models."""
import csv,sys,numpy as np
from multiprocessing import Pool
T0,P0=2122.61436,15.478645
def cover(z,k,n=60):
    """light lost when a dark disk of size k crosses at distance z, edge darkening u1,u2 given later: returns lost light for 1, mu, mu^2"""
    z=np.abs(z)[:,None];r=np.clip(z-k,0,1)+(np.clip(z+k,0,1)-np.clip(z-k,0,1))*(.5-.5*np.cos(np.pi*(np.arange(n)+.5)/n));w=(np.clip(z+k,0,1)-np.clip(z-k,0,1))*.5*np.pi/n*np.sin(np.pi*(np.arange(n)+.5)/n)
    a=np.arccos(np.clip((z*z+r*r-k*k)/np.maximum(2*z*r,1e-9),-1,1))*2*r*w;m=np.sqrt(np.clip(1-r*r,0,1));return a.sum(1),(a*m).sum(1),(a*m*m).sum(1)
def flux(z,k,u1,u2):
    a,b,c=cover(z,k);return 1-(a*(1-u1-u2)+b*(u1+2*u2)-c*u2)/(np.pi*(1-u1/3-u2/6))
def sep(x,P,ar,b,ec,es):
    """distance of the disks near the dip; ar = half axis / star radius, b = offset at the middle"""
    e2=ec*ec+es*es;v=2*np.pi*ar/P*(1+es)/np.sqrt(1-e2);return np.hypot(b,v*x)
def pieces(use=None):
    o=[]
    for s in(4,30,97,107,108):
        t,f=np.load(f'd/lc{s}.npy').T;k=np.round((t-T0)/P0);ex=(1800 if s<27 else 600 if s<56 else 200)/86400
        for j in sorted(set(k)):
            if (s,j) in((97,117),(97,118),(108,141)):continue   # start of a sector or stray light
            x=t-T0-j*P0;q=abs(x)<.5
            if (abs(x)<.14).sum()<8:continue
            X,Y=x[q],f[q]
            if ex<.003:m=len(X)//3*3;X=X[:m].reshape(-1,3).mean(1);Y=Y[:m].reshape(-1,3).mean(1);ex2=ex*3
            else:ex2=ex
            Y=Y/np.median(Y);e=1.48*np.median(abs(np.diff(Y)))/1.414;o.append((s,int(j),X,Y,e,ex2))
    return o
L=pieces();O=np.load('orb.npy');C=np.load('orbC.npy')
def lnl(p,full=False):
    dt,dP,k,lr,b,u1,u2,ec,es=p
    if not(0<k<.3 and 0<=b<1+k and 0<u1<1 and 0<u2<1 and ec*ec+es*es<.8):return -np.inf
    ar=(10**lr*(P0/365.25)**2)**(1/3)*215.03;c=0;R=[]   # lr = log10 of density in suns
    for s,j,X,Y,e,ex in L:
        x=X-dt-(j-60)*dP;M=np.mean([flux(sep(x+ex*a,P0,ar,b,ec,es),k,u1,u2) for a in(-.4,-.2,0,.2,.4)],0);A=np.c_[M,M*X,M*X*X];w=1/e;q=np.linalg.lstsq(A,Y,rcond=None)[0];r=(Y-A@q)/e;r=np.clip(r,-5,5);c+=(r@r);R.append((s,j,(r@r)/len(r)))
    pr=((u1-.28)/.1)**2+((u2-.27)/.1)**2+((ec-O[0])**2/C[0,0]+(es-O[1])**2/C[1,1]-0)
    return (-.5*(c/1.1+pr),R) if full else -.5*(c/1.1+pr)
def chain(seed,n=3500):
    g=np.random.default_rng(seed);p=np.array([0,0,.094,-.15,.3,.28,.27,O[0],O[1]]);s=np.array([.0015,2e-5,.0012,.05,.1,.06,.06,C[0,0]**.5,C[1,1]**.5]);l=lnl(p);o=[];S=np.diag(s**2)*.3;acc=0
    for i in range(n):
        if i in(600,1200,1800):S=np.cov(np.array(o[i//2:]).T)*.6+np.diag(s**2)*1e-5
        q=g.multivariate_normal(p,S);q[4]=abs(q[4]);m=lnl(q)
        if np.log(g.random())<m-l:p,l=q,m;acc+=1
        o.append(p)
    return np.array(o[n//2:])
def pc(x,f='%.4f'):a=np.percentile(x,[16,50,84]);return (f+' (+'+f+' -'+f+')')%(a[1],a[2]-a[1],a[1]-a[0])
if __name__=='__main__':
    with Pool(8) as p:H=p.map(chain,range(8))
    m=np.array([h.mean(0) for h in H]);Z=np.concatenate(H);print('dips used',[(l[0],l[1]) for l in L],'chains agree within (errors):',(m.std(0)/Z.std(0)).round(2))
    print('misfit per dip',[(a,b,round(c,2)) for a,b,c in lnl(Z.mean(0),True)[1]])
    k,rho,b=Z[:,2],10**Z[:,3],Z[:,4];P=P0;g=np.random.default_rng(1);K=g.normal(O[2],C[2,2]**.5,len(Z));e2=Z[:,7]**2+Z[:,8]**2
    print('period %s, dip at BTJD %s'%(pc(P0+Z[:,1],'%.6f'),pc(T0+Z[:,0]+60*P0,'%.4f')));print('size ratio',pc(k),'offset',pc(b,'%.2f'),'density of the host (suns)',pc(rho,'%.3f'))
    ar=(rho*(P/365.25)**2)**(1/3)*215.03;ci=b/ar*(1+Z[:,8])/(1-e2);si=np.sqrt(1-ci**2);g2=2*np.pi*K*1e5*np.sqrt(1-e2)/(P*86400*(k/ar)**2*si);print('log gravity of the companion, no weight of the host needed:',pc(np.log10(g2),'%.3f'))
    tm=next(csv.DictReader(open('tm.csv')));x=.8999834;G=12.58879;V=G-(-.02704+.01424*x-.2156*x*x+.01426*x**3);Ks=float(tm['ks_m']);ebv=g.uniform(0,.05,len(Z));Ko=Ks+g.normal(0,float(tm['ks_msigcom']),len(Z))-.35*ebv;Vo=V+g.normal(0,.03,len(Z))-3.1*ebv
    th=10**(.0755*(Vo-Ko)+.5170-.2*Ko)*(1+g.normal(0,.02,len(Z)));R1=th*.5*4.8481e-9*(1000/2.3725)*3.0857e13/695700;M1=rho*R1**3;print('V %.2f K %.2f; size of the host'%(V,Ks),pc(R1,'%.3f'),'weight of the host from size and density',pc(M1,'%.2f'));print('size of the companion',pc(k*R1,'%.4f'))
    R2=k*R1;Mg=g2/27400*R2**2;print('weight of the companion from its gravity and size:',pc(Mg,'%.4f'),'suns =',pc(Mg*1047.6,'%.0f'),'Jupiters')
    from scipy.optimize import brentq
    f=1.0361e-7*K**3*P*(1-e2)**1.5/si**3
    for lab,A in(('finding\'s host 1.069 +- 0.055',g.normal(1.069,.055,len(Z))),('host from size and density',np.clip(M1,.3,3))):
        m2=np.array([brentq(lambda m:m**3/(a+m)**2-q,1e-4,2) for a,q in zip(A[::20],f[::20])]);print('weight of the companion with the',lab,pc(m2,'%.4f'),'share below 0.075: %.2f, below 0.080: %.2f'%((m2<.075).mean(),(m2<.08).mean()))
    print('share of the gravity-and-size weight below 0.075: %.2f, below 0.0125: %.4f'%((Mg<.075).mean(),(Mg<.0125).mean()));np.save('chain.npy',Z[::10])
