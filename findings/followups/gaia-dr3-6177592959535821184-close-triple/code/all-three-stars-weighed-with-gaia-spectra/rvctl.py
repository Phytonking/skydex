"""Ranges and controls of the three-star fit"""
import sys,numpy as np,rv3 as R,nb
from multiprocessing import Pool
b1=np.load('d/one.npy'); b4=np.load('d/four.npy'); b1[11]=min(b1[11],30)
def boot(k): r=np.random.default_rng(k); i=r.integers(0,54,54); return R.fit(b1,idx=i,one=True,n=10)[1]
def boot4(k): r=np.random.default_rng(900+k); i=r.integers(0,54,54); return R.fit(b4,idx=i,n=10)[1]
def shuf(k): r=np.random.default_rng(k); V=R.VZ[r.permutation(54)]; return min(R.fit(b1*np.r_[np.full(4,s),np.ones(11)],V,one=True,n=8)[0] for s in (1,.2))
def sim(a):
    k,s=a; r=np.random.default_rng(k); q=b1.copy(); q[:4]=s; v=R.vel(q,R.VZ); y=[1-R.model(q,i,v)+r.normal(0,1,len(R.W[i]))*R.E[i]*R.CH[i] for i in R.ALL]; return s,R.fit(b1,Y=y,one=True,n=10)[1]
def clock(a):
    dt,V=a; c,p=min((R.fit(b1*np.r_[np.full(4,s),np.ones(11)],V,one=True,n=8) for s in (1,.3)),key=lambda v:v[0]); return dt,c,p[0]
def part(a): n,kw,p=a; c,z=R.fit(p,one=True,n=12,**kw); return n,c,z
f=lambda v:'%.3f (95%%: %.3f to %.3f)'%(np.median(v),*np.percentile(v,[2.5,97.5]))
if __name__=='__main__':
    w=sys.argv[1]
    with Pool(9) as p:
        if w=='boot':
            b=np.array(p.map(boot,range(72),chunksize=1)); np.save('d/b1.npy',b); s=b[:,0]; M=2*s**3
            for n,v in (('scale',s),('pair mass',M),('A',M/1.7991424),('B',M*.7991424/1.7991424),('C',M*.3881399),('R A',1.432759*s),('R B',.8948827*s),('R C',.7681084*s),('system speed',b[:,4]),('share B',b[:,8]),('share C',b[:,9]),('width A',b[:,10]),('width B',b[:,11]),('width C',b[:,12])): print(n,f(v))
        if w=='boot4':
            b=np.array(p.map(boot4,range(54),chunksize=1)); np.save('d/b4.npy',b)
            for n,v in (('scale of A around B',b[:,0]),('scale of B',b[:,1]),('scale of the pair around C',b[:,2]),('scale of C',b[:,3]),('B/A mass, spectra only',.7991424*b[:,0]/b[:,1]),('C/pair mass, spectra only',.3881399*b[:,2]/b[:,3])): print(n,f(v))
        if w=='shuf': v=np.array(p.map(shuf,range(36),chunksize=1)); print('36 shuffled date orders: best %.1f median %.1f; right order %.1f'%(v.min(),np.median(v),R.fit(b1,one=True)[0]))
        if w=='sim':
            o=p.map(sim,[(k,(.85,1.15)[k%2]) for k in range(27)],chunksize=1)
            for s in (.85,1.15): x=np.array([q for a,q in o if a==s]); print('made-up spectra with scale %.2f: found %.3f +- %.3f; share B %.3f +- %.3f share C %.3f +- %.3f (put in %.3f %.3f)'%(s,x[:,0].mean(),x[:,0].std(),x[:,8].mean(),x[:,8].std(),x[:,9].mean(),x[:,9].std(),b1[8],b1[9]))
        if w=='clock':
            m,S=nb.run(nb.Q,lo=1.,hi=4250.); J=[(d,-S(R.T+d,1)[:,[2,5,8]]*R.KM) for d in (0,-20,-10,-7.2,-3,-1,1,3,7.2,10,14.4,20,38.8)]
            for d,c,s in p.map(clock,J,chunksize=1): print('dates moved by %+.1f d: %.1f scale %.2f'%(d,c,s))
        if w=='part':
            a=R.ALL; eq=b1.copy(); eq[11]=eq[12]=eq[10]; J=[('even dates',dict(idx=a[::2]),b1),('odd dates',dict(idx=a[1::2]),b1),('first half (to %.0f)'%R.T[26],dict(idx=a[:27]),b1),('second half',dict(idx=a[27:]),b1),('small widths of B and C fixed at 12',dict(fix=(11,12)),eq)]
            for n,c,z in p.map(part,J,chunksize=1): print('%-36s %.1f scale %.3f pair mass %.2f shares %.3f %.3f'%(n,c,z[0],2*z[0]**3,z[8],z[9]))
