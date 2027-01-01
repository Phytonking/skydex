"""Plant dips of both kinds in quiet parts of the real Kepler light and run the same shape test."""
import numpy as np
from multiprocessing import Pool
import lc
from shape import *
def edge(n,depth):                    # a red dwarf of the right size that cuts the edge of the star and gives the seen depth
    v=np.load('joint%s.npz'%n)['vd'].mean();k=R2[n][0]/R1[n][0];b=np.linspace(.8,1+k,400);d=transit(b,k);return b[np.argmin(abs(d-depth))],k,R1[n][0],v
B={'2677':((.811,.344/1.71,1.71,55.4,1662),edge('2677',1650e-6),(.905,.102/2.36,2.36,52.5)),'5833':((.814,.23/1.57,1.57,40.7,747),edge('5833',760e-6),(.895,.053/1.82,1.82,34.5))}
NAME=['red dwarf behind','red dwarf in front, right size, at the edge','small body in front']
def job(a):
    n,kind,seed=a;rng=np.random.default_rng(seed);k,P,t0,T=lc.S[n];D=LC[n];out=[]
    N=6 if n=='2677' else 3
    while len(out)<N:
        tc=rng.uniform(D[0,0]+3,D[-1,0]-3);ph=(tc-t0+P/2)%P-P/2
        if abs(ph)<4:continue
        m=abs(D[:,0]-tc)<1.6
        if m.sum()<140:continue
        E=D[m].copy();x=(E[:,0]-tc)*24;p=B[n][kind]
        dip=curve('occ',x,0,p[0],p[1],p[2],p[3],p[4]*1e-6) if kind==0 else curve('tr',x,0,p[0],p[1],p[2],p[3],0)
        E[:,1]*=1-dip;r=lc.flat(E,tc,T)
        if r is None:continue
        out.append(np.c_[r[0],r[1],np.full(len(r[0]),r[2])])
    X=binned(np.concatenate(out));pr=0 if kind==2 else 1;return n,kind,*(run((m,n,X,q,0))[0] for q in(1,0) for m in('occ','tr'))
LC={n:lc.load(lc.S[n][0]) for n in lc.S}
if __name__=='__main__':
    for n in B:print(n,'planted in front at the edge: b %.3f'%B[n][1][0])
    with Pool(9) as p:R=p.map(job,[(n,k,s) for n in B for k in(0,1,2) for s in range(20)],1)
    for n in B:
        for k in(0,1,2):
            x=np.array([r[2:] for r in R if r[0]==n and r[1]==k])
            for q,l in((0,'size from mass'),(2,'size free')):
                d=x[:,q+1]-x[:,q];print(n,'planted:',NAME[k],'| fit with',l,'| chi2(in front)-chi2(behind): median %.0f, lowest %.0f, highest %.0f | right answer in %d of %d'%(np.median(d),d.min(),d.max(),((d>0) if k==0 else (d<0)).sum(),len(d)))
