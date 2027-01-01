"""All systems together: chi2 of (a) fully dark companions, (b) light of an equal pair of dwarfs, as a function of one common parallax offset. Plus known dark companions and planted orbits."""
import numpy as np,jf,csv,sys
from multiprocessing import Pool
jf.G4='g4all.csv'
jf.S={'A':('4677064873898524800',1.24,.07,2.323),'B':('5478052665165275776',1.32,.1,1.361),'C':('5286476512216959232',1.47,.09,3.334),'D':('6362128458495488512',1.21,.08,3.318),'E':('5468674518174169984',1.4,.1,3.08),'BH1':('4373465352415301632',.93,.05,.508),'BH2':('5870569352746779008',1.07,.1,3.495),'NS1':('6328149636482597888',.79,.05,2.0)}
B=np.arange(.80,1.2501,.01);Z=np.arange(0,.1201,.01)
def setup(k):
    d=jf.load(k);zp=d['zp'];M=jf.S[k][1];c,q=jf.fit(d,M,jf.grid(k,np.random.default_rng(1)),nf=50)
    if k in('BH1','BH2'):
        q2=[np.r_[jf.grid(k,np.random.default_rng(s))[i][:6],9.] for s in(2,3) for i in range(14,28)];x=jf.fit(d,M,q2,nf=80);q=x[1] if x[0]<c else q
    return d,zp,M,jf.noise(d,q,M)
def bfit(d,M,q):
    c0,q=jf.fit(d,M,[q]);X=[jf.fit(d,M,[q],beta=b) for b in B];C=np.array([x[0] for x in X]);i=min(max(C.argmin(),2),len(B)-3);p=np.polyfit(B[i-2:i+3]-B[i],C[i-2:i+3],2);return B[i]-p[1]/2/p[0],1/np.sqrt(p[0]),c0-C.min(),np.interp(B[i],B,[x[1][6] for x in X]),q
def one(k):
    d,zp,M,q=setup(k);o=[]
    for z in np.r_[zp,Z]:
        d['zp']=z;b,s,c,m,q1=bfit(d,M,q);mu=m/(M+m);o.append((k,round(z,4),M,round(b,4),round(s,4),round(mu*(1-b),4),round(mu*s,4),round(m,3),round(q1[6],3),round(c,1)))
    return o
def plant(a):
    k,f,seed=a;d,zp,M,q=setup(k);c,q=jf.fit(d,M,[q]);m=q[6];mu=m/(M+m);beta=1-f/mu;r1,r2,p,g,K=jf.solve(q,d,M);o,rv,_=jf.model(q,d,M,beta);S_,C_=np.sin(d['psi']),np.cos(d['psi']);rng=np.random.default_rng(seed)
    A=np.array([S_,C_,S_*d['t'],C_*d['t'],d['f']+o]).T;s=np.hypot(d['s'],d['ja']);d['y']=A@p+o*d['zp']+s*rng.standard_normal(len(s));d['v']=rv+g+np.hypot(d['sv'],d['jv'])*rng.standard_normal(len(rv));b,sb,c,mm,_=bfit(d,M,q);return f,mu*(1-b),mu*sb,c
if __name__=='__main__':
    w=csv.writer(open('light.csv','w'));w.writerow('star,offset_mas,giant_msun,beta,beta_err,light_share,light_err,companion_free,companion_dark,cost_dark'.split(','))
    with Pool(9) as p:
        for o in p.imap(one,list(jf.S)):
            print(*o[0],flush=True);w.writerows(o)
        R=np.array(p.map(plant,[('A',f,s) for f in(0,.02) for s in range(60)]))
    for f in(0,.02):x=R[R[:,0]==f];print('planted A f=%.2f: recovered mean %.4f scatter %.4f quoted err %.4f; dark costs >10.9 in %d of %d'%(f,x[:,1].mean(),x[:,1].std(),x[:,2].mean(),sum(x[:,3]>10.9),len(x)))
