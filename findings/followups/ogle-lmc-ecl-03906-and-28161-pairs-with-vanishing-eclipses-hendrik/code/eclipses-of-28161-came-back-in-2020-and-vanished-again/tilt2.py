"""Refine the families of solutions, forecast test (fit to 2021.6, compare with 2023-2025), eclipse seasons, error ranges from redrawn blocks"""
import sys,numpy as np,tilt as M
from multiprocessing import Pool
Z=np.load('d/tilt.npy'); yr=lambda x:1995.8+8000/365.25+x
def fam(q): return 'A' if abs(q[11]-9.4)<.6 and abs(abs(q[8])-.71)<.1 else 'B' if abs(q[11]-17.6)<1.2 and abs(abs(q[8])-.71)<.1 else 'C' if abs(q[11]-20.2)<1 else 'D' if abs(q[11]-13.9)<1 else 'E' if abs(q[11]-9.6)<.3 else '-'
def seasons(q):
    x=np.arange(-8,20,.01); k=np.abs(M.cosi(q,x))<(q[2]+q[3]); i=np.flatnonzero(np.diff(k.astype(int))); s=[]; st=x[0] if k[0] else None
    for j in i:
        if not k[j]: st=x[j+1]
        else: s.append((yr(st) if st is not None else 0,yr(x[j]))); st=None
    if st is not None: s.append((yr(st),yr(x[-1])))
    return s
def loss(p,keep): z=M.res(p); return 9*np.log1p((z[keep]/3)**2).sum()
def sub(a):
    p,keep=a; T=(M.T[keep],)
    from scipy.optimize import least_squares
    f=least_squares(lambda q:M.res(q)[keep],np.clip(p,M.LO+1e-6,M.HI-1e-6),bounds=(M.LO,M.HI),x_scale=M.XS,loss='cauchy',f_scale=3,max_nfev=40); return f.x
if __name__=='__main__':
    best={}
    for r in Z:
        f=fam(r[1:]); 
        if f!='-' and f not in best: best[f]=r[1:]
    old=yr(M.X)<2021.7; new=~old; none=np.r_[0,M.P2,.03,.03,1,1e-9,0,0,0,1,0,9,0]
    with Pool(9) as p:
        F=dict(zip(best,p.starmap(M.fit,[(q,80) for q in best.values()]))); H=dict(zip(best,p.map(sub,[(F[k][1],old) for k in best])))
        for k in F:
            c,q=F[k]; print('family',k,'%.1f'%c,' '.join('%s=%.4g'%z for z in zip(M.NM,q)),'\n    seasons',' '.join('%.1f-%.1f'%s for s in seasons(q)),'| turn of long axis %.1f deg/yr = %.1f yr per turn; most tilted from edge-on %.0f deg'%(np.degrees(q[8]),2*np.pi/abs(q[8]),np.degrees(np.arcsin(min(1,abs(q[9])+abs(q[10]))))))
            h=H[k]; print('    fitted to 2021.6 only: Pn %.2f, seasons %s; misfit 2023-2025: %.0f (no eclipses %.0f, fit to all %.0f)'%(h[11],' '.join('%.1f-%.1f'%s for s in seasons(h)),loss(h,new),loss(none,new),loss(q,new)))
        blk=np.where(M.SRC<2,(M.T/60).astype(int),100000+M.SRC); u=np.unique(blk); idx={b:np.flatnonzero(blk==b) for b in u}; A=min((k for k in F if k in 'A'),key=lambda k:F[k][0]); jobs=[]
        for s in range(54): g=np.random.default_rng(s); jobs.append((F[A][1]+g.normal(0,.3,13)*M.XS,np.concatenate([idx[b] for b in g.choice(u,len(u))])))
        B=np.array(p.map(sub,jobs,chunksize=1))
    np.save('d/best.npy',F[A][1]); np.save('d/boot.npy',B); print('family A, 95% from redrawn blocks:'); 
    for j,n in enumerate(M.NM): print('   %s %.5g to %.5g'%(n,*np.percentile(B[:,j],[2.5,97.5])))
    S=[[s for s in seasons(q) if s[0]>2026] for q in B]; print('   turn per year (deg) %.1f to %.1f'%tuple(np.percentile(np.degrees(B[:,8]),[2.5,97.5])),'next season starts %.1f to %.1f, ends %.1f to %.1f'%(*np.percentile([s[0][0] for s in S if s],[2.5,97.5]),*np.percentile([s[0][1] for s in S if s],[2.5,97.5])))
