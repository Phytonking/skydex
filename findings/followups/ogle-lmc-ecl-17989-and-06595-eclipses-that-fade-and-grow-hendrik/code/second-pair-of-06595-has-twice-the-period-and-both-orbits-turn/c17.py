"""Checks of the 17989 orbit: more starts near the best, shuffled light, redrawn blocks, depth and place by year, left-out years"""
import numpy as np,o17 as S,orb06 as O,dep6
from multiprocessing import Pool
Z=np.load('d/o17.npy'); q0=Z[0,1:]; O.R=S.R0
blk=(O.T/45).astype(int)*100+O.IS; UB=np.unique(blk); I={b:np.flatnonzero(blk==b) for b in UB}; full=(O.T,O.R,O.E,O.IS,O.X)
def setd(k): O.T,O.R,O.E,O.IS,O.X=[v[k] for v in full]
def near(s): setd(slice(None)); g=np.random.default_rng(s); p=q0+g.normal(0,1.5,13)*O.XS; p[11]=np.exp(g.uniform(np.log(10),np.log(100))); p[12]=g.uniform(-12,12); p[10]*=g.choice([-1,1]); return S.fit(p)
def shuf(a):
    s,j=a; O.T,O.R,O.E,O.IS,O.X=full; g=np.random.default_rng(s); O.R=O.R.copy()
    for i in np.unique(O.IS): k=np.flatnonzero(O.IS==i); O.R[k]=O.R[g.permutation(k)]
    p=q0+np.random.default_rng(j).normal(0,1,13)*O.XS if j<4 else S.start(j); p[0]=np.random.default_rng(j+50).uniform(-np.pi,np.pi); z=O.res(np.r_[0,S.P2,.06,.06,1,1e-9,0,0,0,1.2,0,9,0]); return s,9*np.log1p((z/3)**2).sum()-S.fit(p)[0]
def bt(a): s,p=a; g=np.random.default_rng(s); setd(np.concatenate([I[b] for b in g.choice(UB,len(UB))])); return S.fit(p+g.normal(0,.3,13)*O.XS)[1]
if __name__=='__main__':
    with Pool(9) as p:
        N=sorted(p.map(near,range(90),chunksize=1),key=lambda z:z[0]); print('starts near the best:'); seen=[]
        for c,q in N:
            if any(abs(c-x)<.5 for x in seen): continue
            seen.append(c); print('  %.1f'%c,'e %.3f turn %.1f deg/yr swing %.1f yr tilt %.0f to %.0f deg'%(q[6],np.degrees(q[8]),q[11],*np.degrees(np.arcsin(np.clip([q[9]-abs(q[10]),q[9]+abs(q[10])],-1,1)))))
            if len(seen)==8: break
        H=p.map(shuf,[(s,j) for s in range(15) for j in range(9)],chunksize=1); m=[max(v for t,v in H if t==s) for s in range(15)]; print('shuffled light, best gain of 9 starts each:',np.round(sorted(m),0))
        good=[q for c,q in N if c<N[0][0]+4]; B=np.array(p.map(bt,[(s,good[s%len(good)]) for s in range(72)],chunksize=1))
    q=N[0][1]; np.save('d/best17.npy',q); np.save('d/boot17.npy',B); print('kept solutions',len(good))
    for i,n in enumerate(O.NM): print('  ',n,'%.5g'%q[i],'95%% %.5g to %.5g'%tuple(np.percentile(B[:,i],[2.5,97.5])))
    print('   turn deg/yr %.1f (%.1f to %.1f)'%(np.degrees(q[8]),*np.percentile(np.degrees(B[:,8]),[2.5,97.5]))); L=[]
    def d(q,Y):
        x=Y-1995.8-9000/365.25+np.arange(2000)/2000*S.P2/365.25; m=O.model(q,x); p=((9000+x*365.25-6000)/S.P2)%1; o=[]
        i=m.argmin(); o+=[-m[i],p[i]]; j=np.abs((p-p[i]+.5)%1-.5)>.15; h=np.flatnonzero(j)[m[j].argmin()]; return o+[-m[h],p[h]]
    for Y in (1995,2000,2002,2004,2006,2008,2010,2011,2012,2013,2014,2015,2016,2017,2018,2020,2022,2024,2026,2028,2030):
        b=np.array([d(z,Y) for z in B]); c=d(q,Y); print('  %d deepest %.1f%% at %.3f, other %.1f%% at %.3f; deepest, 95%%: %.1f to %.1f'%(Y,*c,*np.percentile(b[:,0],[2.5,97.5]))); L.append((Y,c[0]))
    open('p_17989.csv','w').write('x,y\n'+''.join('%d,%.1f\n'%v for v in L))
