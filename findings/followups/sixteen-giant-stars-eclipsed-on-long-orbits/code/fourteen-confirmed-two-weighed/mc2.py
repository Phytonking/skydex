"""Uncertainties of sizes and tilt (light, with e sin w from the spectra), then masses, radii, next eclipses."""
import sys,time,numpy as np,multiprocessing as mp
from two import mk
SEC=75;pc=lambda a,d=3:('%%.%df (%%.%df to %%.%df)'%(d,d,d))%tuple(np.nanpercentile(a,[50,16,84]))
def chain(a):
    k,seed=a;s=mk(k);b=np.genfromtxt(f'c_{k}.csv',delimiter=',')[0][1:];z=np.genfromtxt(f'c_again_{k}.csv',delimiter=',');es,se=np.median(z[:,2]),max(z[:,2].std(),.003);s.T=s.T[:0];s.V=s.V[:0];s.S=s.S[:0]
    lo,hi=s.bounds();fr=np.array([i for i in range(len(b)) if i not in(4,5)]);R=np.random.default_rng(seed);sc=np.array([.02,.1,.003,.005,.002,.002,.003,.03]+[.01]*len(s.B));r=s.res(b);s.e=s.e*np.sqrt(max(1,(r**2).sum()/len(r)))
    def lp(x):
        q=b.copy();q[fr]=x
        if (q<lo).any() or (q>hi).any():return -1e99
        return -.5*(s.res(q)**2).sum()-.5*((q[9]-1)/.1)**2-.5*((q[3]-es)/se)**2
    d=len(fr);n=2*d+4;X=b[fr]+sc*.3*R.normal(size=(n,d));X=np.clip(X,lo[fr]+1e-5,hi[fr]-1e-5);L=np.array([lp(x) for x in X]);o=[];t0=time.time()
    while time.time()-t0<SEC:
        for h in(0,1):
            O=np.arange(1-h,n,2)
            for i in range(h,n,2):
                j,m=R.choice(O,2,replace=False);y=X[i]+(1. if R.random()<.15 else 1.7/np.sqrt(2*d))*(X[j]-X[m])+sc*1e-3*R.normal(size=d);l=lp(y)
                if np.log(R.random())<l-L[i]:X[i]=y;L[i]=l
        o.append(X.copy())
    o=np.array(o);Y=o[len(o)*2//5:].reshape(-1,d);Q=np.tile(b,(len(Y),1));Q[:,fr]=Y;return Q,len(o)
if __name__=='__main__':
    from astropy.time import Time
    with mp.Pool(8) as po:A=po.map(chain,[(k,i) for k in('s01','s03') for i in range(4)],chunksize=1)
    for h,k in enumerate(('s01','s03')):
        C=A[4*h:4*h+4];s=mk(k);R=np.random.default_rng(5);X=np.concatenate([c[0] for c in C]);print('=====',k,'steps',[c[1] for c in C]);m=np.array([np.median(c[0],0) for c in C]);print('spread of chain medians over width',' '.join('%s %.2f'%(n,a/b) for n,a,b in zip(s.names,m.std(0),X.std(0)) if b>0))
        X=X[R.choice(len(X),4000)]
        for i,n in enumerate(s.names):
            if n not in('K','g'):print('  ',n,pc(X[:,i],4))
        z=np.genfromtxt(f'c_again_{k}.csv',delimiter=',');z=z[R.integers(0,len(z),4000)];K1=z[:,0];K2=z[:,1]+R.normal(0,1.2 if k=='s01' else .05,4000)
        P,T,ec,es=X[:,:4].T;r1,r2,ci=X[:,6:9].T;e=np.hypot(ec,es);f=1.0361e-7*(K1+K2)**2*P*(1-e*e)**1.5/(1-ci**2)**1.5;M1,M2=f*K2,f*K1;a=((M1+M2)*(P/365.25)**2)**(1/3)*215.03
        for n,c,d in(('e',e,4),('w',np.degrees(np.arctan2(es,ec)),1),('tilt',np.degrees(np.arccos(ci)),2),('K1',K1,2),('K2',K2,2),('M1',M1,2),('M2',M2,2),('sum',M1+M2,2),('a',a,0),('R1',r1*a,1),('R2',r2*a,1),('log g 1',np.log10(27400*M1/(r1*a)**2),2),('log g 2',np.log10(27400*M2/(r2*a)**2),2)):print('  ',n,pc(c,d))
        np.savetxt(f'd/post_{k}.csv',np.c_[X,K1,K2,M1,M2,a],delimiter=',')
        co=np.array([s.conj2(x) for x in X[:800]])
        for n,c in(('deep',T[:800]),('shallow',co)):
            for j in(0,1):t=c+(np.ceil((4412-np.median(c))/np.median(P))+j)*P[:800];print('   next',n,Time(np.median(t)+2457000,format='jd').iso[:16],'+- %.2f d'%t.std())
        D=[]
        for x in X[:150]:
            u=np.linspace(-15,15,1201);r=[]
            for c in(x[1],s.conj2(x)):
                y=s.loss(x,c+u,'GG',x[s.names.index('l2_GG')]);r+=[-2.5*np.log10(1-y.max()),(y>1e-4).sum()*.025,(y>.97*y.max()).sum()*.025]
            D.append(r)
        for n,c in zip(('deep mag G','length d','flat d','shallow mag G','length d','flat d'),np.array(D).T):print('  ',n,pc(c,2))
