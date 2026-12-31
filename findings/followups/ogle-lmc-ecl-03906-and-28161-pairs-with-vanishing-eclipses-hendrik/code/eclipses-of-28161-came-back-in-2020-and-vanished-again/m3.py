"""MACHO against the orbits: every exposure near the predicted dips, neighbour stars in the low exposures, shuffles, and all families refitted with MACHO included"""
import numpy as np,macho28 as H,tilt as M,tilt2 as U,contextlib,io
from multiprocessing import Pool
with contextlib.redirect_stdout(io.StringIO()): t,r,e=H.light()
P2=H.P2; s=H.mad(r); yr=1995.8+t/365.25; x=(t-8000)/365.25; p=((t-6000)/P2)%1; q0=np.load('d/best.npy'); SH=np.arange(-.08,.0801,.005)
def lossr(z,k=None):
    w=np.ones(len(z))
    for _ in range(8): o=(z*w).sum()/w.sum(); w=1/(1+((z-o)/s/3)**2)
    return 9*np.log1p(((z-o)/s/3)**2).sum()
def mods(q): return [M.model(np.r_[q[0]+2*np.pi*d,q[1:]],x) for d in SH]
def gain(r,ms): z=np.array([lossr(r-m) for m in ms]); return lossr(r)-z.min(),SH[z.argmin()]
def resM(q):
    m=M.model(q,x); z=r-m; w=1/(1+(z/s/3)**2); return (z-(z*w).sum()/w.sum())/s
def joint(a):
    from scipy.optimize import least_squares
    q,d=a; q=np.clip(q,M.LO+1e-6,M.HI-1e-6); q[1]+=d*P2/3000
    f=least_squares(lambda v:np.r_[M.res(v),resM(v)],q,bounds=(M.LO,M.HI),x_scale=M.XS,loss='cauchy',f_scale=3,max_nfev=80); v=f.x
    return 2*f.cost,9*np.log1p((M.res(v)/3)**2).sum(),lossr(r-M.model(v,x)),v
def early(q):
    X=np.arange(-20,20,.01); k=np.abs(M.cosi(q,X))<q[2]+q[3]; j=np.flatnonzero(np.diff(k.astype(int))); return ' '.join(('+' if not k[i] else '-')+'%.1f'%U.yr(X[i]) for i in j)
if __name__=='__main__':
    print('exposures 1992.6-1995 with phase within 0.05 of a predicted dip (year, phase, light %, orbit % without shift)')
    for a,b in ((.17,.29),(.69,.83)):
        k=(yr<1995.3)&(p>a)&(p<b); print('  ',' | '.join('%.2f %.3f %.1f %.1f'%v for v in zip(yr[k],p[k],r[k],M.model(q0,x[k]))))
    ids=[i for i in open('ids.txt').read().split() if i!='33']; L=t[(yr<1994)&(p>.7)&(p<.76)&(r<-5)]; out=[]
    for i in ids+['176','29']:
        for v in H.read(i):
            T,y,_,W=v.T; T=np.round(T,4)
            if len(T)<100: continue
            for w in (0,1): 
                if (W==w).sum()>20: y[W==w]-=np.median(y[W==w])
            sc=H.mad(y); o=[y[np.argmin(abs(T-l))]/max(sc,.01) if abs(T-l).min()<.001 else np.nan for l in L]
            if i in('176','29'): print('  neighbour',i,'change in mag at the low exposures',np.round(np.array(o)*max(sc,.01),3),'scatter %.3f'%sc)
            else: out.append(o)
    out=np.array(out); print('  %d light curves of other stars in the same exposures: median shift in own scatter'%len(out),np.round(np.nanmedian(out,0),2),'share more than 3 scatter fainter',np.round(np.nanmean(out>3,0),2))
    ms=mods(q0); g0,d0=gain(r,ms); print('old orbit, clock shift free within 0.08: gain %.1f at shift %.3f'%(g0,d0)); g=np.random.default_rng(3); N=[]
    for _ in range(2000):
        i=np.arange(len(r)); early_=yr<1996
        i[early_]=g.permutation(i[early_]); i[~early_]=g.permutation(i[~early_]); N.append(gain(r[i],ms)[0])
    N=np.array(N); print('  light shuffled among exposures (separately before and after 1996), 2000 times: 95%% %.1f, largest %.1f, share as good %.4f'%(np.percentile(N,95),N.max(),(N>=g0).mean()))
    Z=np.load('d/tilt.npy'); best={}
    for z in Z:
        f=U.fam(z[1:]) if U.fam(z[1:])!='-' else None
        if f: 
            f+= '+' if z[9]>0 else '-'
            if f not in best: best[f]=z[1:]
    jobs=[(k,q,d) for k,q in best.items() for d in np.linspace(-.12,.12,9)]
    with Pool(9) as pl: R=pl.map(joint,[(q,d) for _,q,d in jobs],chunksize=1)
    print('misfit of MACHO without eclipses %.1f'%lossr(r)); keep={}
    for (k,_,_),v in zip(jobs,R):
        if k not in keep or v[0]<keep[k][0]: keep[k]=v
    for k,v in sorted(keep.items(),key=lambda z:z[1][0]): print('family',k,'all %.1f = later light %.1f + MACHO %.1f'%v[:3],'| swing %.2f yr, turn %.1f deg/yr, e %.3f, P %.5f | changes %s'%(v[3][11],np.degrees(v[3][8]),v[3][6],v[3][1],early(v[3])))
    b=min(keep.values(),key=lambda z:z[0]); np.save('d/joint.npy',b[3])
