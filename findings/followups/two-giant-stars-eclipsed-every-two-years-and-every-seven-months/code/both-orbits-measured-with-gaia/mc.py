"""Uncertainties of both orbits (four separate chains each), sizes, masses for a range of mass ratios, next eclipses."""
import sys,time,numpy as np,multiprocessing as mp
from duo import *
SEC=190
def setup(k):s=mk(k);b=np.genfromtxt(f'c_{k}.csv',delimiter=',');b=b[b[:,1]==1][0][2:];lo,hi=s.bounds();fx=[i for i,n in enumerate(s.names) if k=='aql' and n in('l2_GG','l2_GB','l2_GR')];fr=[i for i in range(len(b)) if i not in fx];return s,b,lo,hi,np.array(fr)
def chain(a):
    k,seed=a;s,b,lo,hi,fr=setup(k);R=np.random.default_rng(seed);sc=np.array([.02,.1,.003,.02,.5,.4,.002,.001,.003,.03]+[.01]*len(s.B))
    def lp(x):
        q=b.copy();q[fr]=x
        if (q<lo).any() or (q>hi).any() or np.hypot(q[2],q[3])>.9:return -1e99
        return -.5*(s.res(q)**2).sum()-np.log(max(np.hypot(q[2],q[3]),1e-4))-.5*((q[9]-1)/.1)**2
    d=len(fr);n=2*d+4;X=b[fr]+sc[fr]*.3*R.normal(size=(n,d));X=np.clip(X,lo[fr]+1e-5,hi[fr]-1e-5);L=np.array([lp(x) for x in X]);o=[];t0=time.time();na=ns=0
    while time.time()-t0<SEC:
        for h in(0,1):
            O=np.arange(1-h,n,2)
            for i in range(h,n,2):
                if R.random()<.3:u=(R.random()+1)**2/2;j=R.choice(O);y=X[j]+u*(X[i]-X[j]);a_=(d-1)*np.log(u)
                else:j,m=R.choice(O,2,replace=False);y=X[i]+(1. if R.random()<.15 else 1.7/np.sqrt(2*d))*(X[j]-X[m])+sc[fr]*1e-3*R.normal(size=d);a_=0
                l=lp(y);ns+=1
                if np.log(R.random())<l-L[i]+a_:X[i]=y;L[i]=l;na+=1
        o.append(X.copy())
    o=np.array(o);return o[len(o)*2//5:],na/ns,len(o)
pc=lambda a,d=3:('%%.%df (%%.%df to %%.%df)'%(d,d,d))%tuple(np.nanpercentile(a,[50,16,84]))
if __name__=='__main__':
    from astropy.time import Time
    with mp.Pool(8) as po:A=po.map(chain,[(k,i) for k in('cep','aql') for i in range(4)],chunksize=1)
    for h,k in enumerate(('cep','aql')):
        R=A[4*h:4*h+4];s,b,lo,hi,fr=setup(k);print('=====',k,'steps',[r[2] for r in R],'accepted',[round(float(r[1]),2) for r in R]);m=np.array([np.median(x.reshape(-1,len(fr)),0) for x,_,_ in R]);Y=np.concatenate([x.reshape(-1,len(fr)) for x,_,_ in R]);print('chain medians, spread over width:',' '.join('%s %.2f'%(s.names[i],v) for i,v in zip(fr,m.std(0)/Y.std(0))))
        Y=Y[np.random.default_rng(0).choice(len(Y),3000)];X=np.tile(b,(len(Y),1));X[:,fr]=Y;np.savetxt(f'd/post_{k}.csv',X,delimiter=',')
        for i in fr:print(' ',s.names[i],pc(X[:,i],4))
        P,T,ec,es,K,g,r1,r2,ci=X[:,:9].T;e=np.hypot(ec,es);print('  e',pc(e),'w',pc(np.degrees(np.arctan2(es,ec)),1),'tilt',pc(np.degrees(np.arccos(ci)),2),'r2/r1',pc(r2/r1),'95%% top of e %.3f'%np.percentile(e,95))
        l=X[:,s.names.index('l2_Zr')];lg=X[:,s.names.index('l2_Zg')];J=(r1/r2)**2;print('  surface brightness star 2/giant: green',pc(lg/(1-lg)*J,1),'red',pc(l/(1-l)*J,1))
        f=1.0361e-7*K**3*P*(1-e*e)**1.5;print('  mass function',pc(f))
        for q in(.7,.85,1.,1.2):
            m1=f*(1+q)**2/q**3/(1-ci**2)**1.5;a=(m1*(1+q)*(P/365.25)**2)**(1/3)*215.03;print('  partner/giant %.2f: giant %s suns, partner %s, radii %s and %s, distance %s'%(q,pc(m1,2),pc(q*m1,2),pc(r1*a,1),pc(r2*a,1),pc(a,0)))
        oth=np.array([s.conj2(x) for x in X[:1000]]);pe=np.array([s.peri(x) for x in X[:1000]])
        for n_,c in(('deep',T[:1000]),('other',oth),('closest approach',pe)):
            for j in range(1,3):t=c+(np.ceil((4412-np.median(c))/np.median(P))+j-1)*P[:1000];print('  next',n_,Time(np.median(t)+2457000,format='jd').iso[:16],'+- %.2f d'%t.std())
        D=[]
        for x in X[:150]:
            u=np.linspace(-20,20,1601);r=[]
            for c in(x[1],s.conj2(x)):
                for bb in('Zg','Zr'):
                    y=s.loss(x,c+u,bb,x[s.names.index('l2_'+bb)]);r.append(y.max())
                r+=[(y>1e-4).sum()*.025,(y>.97*y.max()).sum()*.025]
            D.append(r)
        for n_,c in zip(('deep: green','red','length d','flat d','other: green','red','length d','flat d'),np.array(D).T):print('  ',n_,pc(c,3))
