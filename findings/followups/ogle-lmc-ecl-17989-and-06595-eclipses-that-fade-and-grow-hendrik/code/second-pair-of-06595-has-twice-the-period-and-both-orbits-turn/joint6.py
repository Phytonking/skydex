"""06595: orbit fitted to OGLE, Gaia and MACHO together; ranges from redrawn blocks; depth by year; planted eclipses in MACHO"""
import sys,numpy as np,contextlib,io,orb06 as O
from scipy.optimize import least_squares
from multiprocessing import Pool
import unseen as U
with contextlib.redirect_stdout(io.StringIO()): TM,RM=U.macho()
RM=RM-np.median(RM); O.T=np.r_[O.T,TM]; O.R=np.r_[O.R,RM]; O.E=np.r_[O.E,np.full(len(TM),U.mad(RM))]; O.IS=np.r_[O.IS,np.full(len(TM),4)]; O.X=(O.T-9000)/365.25
blk=(O.T/45).astype(int)*10+O.IS; UB=np.unique(blk); I={b:np.flatnonzero(blk==b) for b in UB}
def one(s): return O.fit(O.start(s+20000),60)
def bt(a):
    s,q=a; g=np.random.default_rng(s); k=np.concatenate([I[b] for b in g.choice(UB,len(UB))]); p=np.clip(q+g.normal(0,.3,13)*O.XS,O.LO+1e-6,O.HI-1e-6)
    return least_squares(lambda v:O.res(v)[k],p,bounds=(O.LO,O.HI),x_scale=O.XS,loss='cauchy',f_scale=3,max_nfev=40).x
if __name__=='__main__':
    import dep6
    with Pool(9) as p:
        Z=sorted(p.map(one,range(108),chunksize=1),key=lambda z:z[0]); z=O.res(np.r_[0,O.P0,.04,.04,1,1e-9,0,0,0,1.2,0,9,0]); print('points',len(O.T),'no eclipses %.0f'%(9*np.log1p((z/3)**2).sum())); seen=[]
        for c,q in Z:
            if any(abs(c-x)<.7 for x in seen): continue
            seen.append(c); print('%.1f'%c,' '.join('%s=%.4g'%v for v in zip(O.NM,q)))
            if len(seen)==8: break
        q=Z[0][1]; alt=[(c,v) for c,v in Z if c<Z[0][0]+6]; print('solutions within 6:',len(alt),'swing',sorted(set(round(v[11]) for _,v in alt)))
        B=np.array(p.map(bt,[(s,alt[s%len(alt)][1]) for s in range(90)],chunksize=1))
    np.save('d/bestj.npy',q); np.save('d/bootj.npy',B)
    for i,n in enumerate(O.NM): print(n,'%.6g'%q[i],'95%% %.6g to %.6g'%tuple(np.percentile(B[:,i],[2.5,97.5])))
    print('turn %.2f (%.2f to %.2f) deg/yr'%(np.degrees(q[8]),*np.percentile(np.degrees(B[:,8]),[2.5,97.5]))); L=[]
    for Y in (1993,1996,1999,2002,2005,2008,2010,2012,2014,2016,2018,2020,2022,2024,2026,2028,2030,2033,2036,2040):
        b=np.array([dep6.d(z,Y) for z in B]); c=dep6.d(q,Y); lo,hi=np.percentile(b[:,[0,2]].mean(1),[2.5,97.5]); print(Y,'eclipse 1 %.1f%% at %.3f, eclipse 2 %.1f%% at %.3f; mean depth 95%% %.1f to %.1f'%(*c,lo,hi)); L.append((Y,(c[0]+c[2])/2))
    open('p_model.csv','w').write('x,y\n'+''.join('%d,%.1f\n'%v for v in L))
    k=O.IS==4; g=np.random.default_rng(1); full=np.load('d/best06.npy'); t=O.T[k]; r=O.R[k]; o=[]
    for d in g.uniform(.12,.4,20): v=np.r_[full[0]+2*np.pi*d,full[1:]]; o.append(U.size(t,r+O.model(v,O.X[k]),U.mad(r),np.zeros(k.sum()),v)[0])
    print('MACHO, eclipses of the first orbit planted at 20 other times: found size %.2f, scatter %.2f'%(np.mean(o),np.std(o)))
