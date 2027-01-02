"""Uncertainties of the joint orbit (six separate chains), masses and sizes, eclipse times and forecast."""
import sys,time,numpy as np,multiprocessing as mp
import joint as M
from joint import *
SC=np.array([.01,.3,.004,.01,.8,.5,.0006,.0004,.004,.006])
def lp(q):
    if (q<LO).any() or (q>HI).any() or np.hypot(q[2],q[3])>.96:return -1e99
    return -.5*(rob(q)**2).sum()-np.log(np.hypot(q[2],q[3]))
def chain(seed):
    R=np.random.default_rng(seed);b=np.genfromtxt('best.csv',delimiter=',')[seed%4];n=30;X=b+SC*.5*R.normal(size=(n,10));X[:,8]=abs(X[:,8]);L=np.array([lp(x) for x in X]);o=[];t0=time.time();na=0;ns=0
    while time.time()-t0<75:
        for h in(0,1):
            I=np.arange(h,n,2);O=np.arange(1-h,n,2)
            for i in I:
                if R.random()<.5:
                    u=(R.random()+1)**2/2;j=R.choice(O);y=X[j]+u*(X[i]-X[j]);a=9*np.log(u)
                else:
                    j,k=R.choice(O,2,replace=False);y=X[i]+(1. if R.random()<.15 else .53)*(X[j]-X[k])+SC*1e-3*R.normal(size=10);a=0
                l=lp(y);ns+=1
                if np.log(R.random())<l-L[i]+a:X[i]=y;L[i]=l;na+=1
        o.append(X.copy())
    o=np.array(o);return o[len(o)*2//5:],na/ns,len(o)
def conj(q):
    P,tp,ec,es=q[:4];e=np.hypot(ec,es);w=np.arctan2(es,ec);o=[]
    for a in(-np.pi/2,np.pi/2):v=a-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(v/2));o.append(tp+P/2/np.pi*(E-e*np.sin(E)))
    return o
if __name__=='__main__':
    with mp.Pool(6) as po:R=po.map(chain,range(6),chunksize=1)
    print('steps',[r[2] for r in R],'accepted',[round(r[1],2) for r in R]);m=np.array([[np.median(x[...,i]) for i in range(10)] for x,_,_ in R]);X=np.concatenate([x.reshape(-1,10) for x,_,_ in R]);print('spread of chain medians / width:',(m.std(0)/X.std(0)).round(2))
    R_=np.random.default_rng(0);X=X[R_.choice(len(X),6000)];np.savetxt('d/post.csv',X[:1500],delimiter=',');pc=lambda a,d=3:('%%.%df (%%.%df to %%.%df)'%(d,d,d))%tuple(np.percentile(a,[50,16,84]))
    P,tp,ec,es,K,g,r1,r2,ci,l2=X.T;e=np.hypot(ec,es);w=np.degrees(np.arctan2(es,ec));i=np.degrees(np.arccos(ci))
    for n,a,d in(('P',P,3),('peri',tp,2),('e',e,3),('w',w,1),('K',K,1),('mean speed',g,1),('r1/a',r1,4),('r2/a',r2,4),('tilt',i,2),('share of light of star 2',l2,3),('surface brightness 2/1',l2/(1-l2)*(r1/r2)**2,2)):print(n,pc(a,d))
    f=1.0361e-7*K**3*P*(1-e*e)**1.5;print('mass function',pc(f))
    for q in(.9,1.,1.1):
        m1=f*(1+q)**2/q**3/np.sin(np.radians(i))**3;a=((m1*(1+q))*(P/365.25)**2)**(1/3)*215.03;print('if partner/giant = %.1f: giant %s suns, radii %s and %s suns, closest approach %s suns'%(q,pc(m1,2),pc(r1*a,1),pc(r2*a,1),pc(a*(1-e),0)))
    c=np.array([conj(x) for x in X[:2000]]);print('eclipse middles BTJD: first',pc(c[:,0],2),'second',pc(c[:,1],2),'gap',pc(c[:,1]-c[:,0],2))
    from astropy.time import Time
    for n,j in(('first',0),('second',1)):
        t=c[:,j]+np.ceil((4412-c[:,j])/P[:2000])*P[:2000];print('next',n,Time(np.median(t)+2457000,format='jd').iso[:16],'+- %.2f d'%t.std())
    dl=[]
    for x in X[:300]:
        u=np.linspace(-4,4,801);r=[]
        for j in(0,1):y=light(x,conj(x)[j]+u);k=y<.999;r+=[1-y.min(),k.sum()*.01,(y<y.min()+.02*(1-y.min())+.0005).sum()*.01]
        dl.append(r)
    for n,a in zip(('first deepest','first length d','first flat part d','second deepest','second length d','second flat part d'),np.array(dl).T):print(n,pc(a,3))
    b=X[np.argmax([lp(x) for x in X[:3000]])];np.savetxt('c_best.csv',b[None],delimiter=',')
