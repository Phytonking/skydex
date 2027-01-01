"""Ring-averaged line strengths, then rotation temperature and ortho/para ratio. Noise: the same nine-line fit moved elsewhere in the same spectra."""
import sys,os,numpy as np;from lines import *;import water
H26=water.load('d/h2o_26.txt');ALL=WET+DRY
def pattern(T,fo):
    s=water.shine(H26,T,'001',fo);return np.array([sum(p/w for w,p,*_ in s if abs(w-l)<.00045) for l in ALL])
TG=np.r_[np.arange(5,31,1.),35,40,50,60,80,100];PO=[];PP=[]
for T in TG:a=pattern(T,1.);b=pattern(T,0.);PO.append(a);PP.append(b)
PO=np.array(PO);PP=np.array(PP)
def solve(a,C,fixT=None):
    W=np.linalg.inv(C);best=None
    for i,T in enumerate(TG):
        if fixT and T!=fixT:continue
        A=np.c_[PO[i],PP[i]];M=A.T@W@A;p=np.linalg.solve(M,A.T@W@a);x=(a-A@p)@W@(a-A@p)
        if best is None or x<best[0]:best=(x,T,p[0],p[1],p[0]/p[1])
    return best
def get(o,rs,**kw):
    N=[n for n in(1,2,3) if os.path.exists(f'd/ring_{o}_{n}.npz')];L=[l*(1+V[o]/C) for l in ALL];A=[];B=[]
    for r in rs:
        for n in N:
            w,D,S=load(o,n);A.append(fit(w,D,S[r],L,**kw)[0]);B.append(moved(w,D,S[r],ALL,V[o],**kw))
    A=np.array(A).reshape(len(rs),len(N),9);B=np.array(B).reshape(len(rs),len(N),-1,9);return A,B
def combine(A,B):   # rings weighted by scatter, pointings equally
    a=A.mean(1);b=B.mean(1);s=np.nanstd(b,1);w=1/np.nanmean(s,1)**2;w/=w.sum();a=(w[:,None]*a).sum(0);b=(w[:,None,None]*b).sum(0);b-=np.nanmean(b,0);return a,b,w
rng=np.random.default_rng(3)
def draws(b,n=1500):   # each line takes its own random place in the moved fits
    return np.array([rng.choice(b[np.isfinite(b[:,i]),i],n) for i in range(b.shape[1])]).T
def common(a,s,d):
    p=pattern(12.,.75);p=p/p[2];W=1/s**2;f=lambda v:(v*p*W).sum(-1)/(p*p*W).sum();return f(a),f(d).std()
def tell(a,b,tag,full=False):
    s=np.nanstd(b,0);Cv=np.diag(s**2);r=solve(a,Cv);i=list(TG).index(r[1]);m=PO[i]*r[2]+PP[i]*r[3];sim=np.array([solve(m+v,Cv)[1:] for v in draws(b,400)]);lo,hi=np.percentile(sim[:,3],[16,84]);l2,h2=np.percentile(sim[:,3],[2.5,97.5]);t=np.percentile(sim[:,0],[2.5,16,84,97.5])
    print('%-26s T %3g (%g-%g; 95%% %g-%g) ortho/para %.2f (%.2f-%.2f; 95%% %.2f-%.2f) chi2 %.1f'%(tag,r[1],t[1],t[2],t[0],t[3],r[4],lo,hi,l2,h2,r[0]),flush=True)
    return r
def job(a):
    o,rs,kw,tag=a;A,B=get(o,rs,**kw);return a,A,B
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('001',[0,1,2,3],{},'Ceres all rings')]+[('001',[0,1,2,3],k,str(k)) for k in(dict(fw=.0008),dict(fw=.0010),dict(fw=.0011),dict(dk=.01),dict(dk=.03),dict(clip=6))]+[('005',[0,1,2,3],{},'Pallas'),('006',[0,1,2,3],{},'Hygiea')]
    J=[j for j in J if os.path.exists(f'd/ring_{j[0]}_1.npz')]
    with Pool(8) as p:R=p.map(job,J,chunksize=1)
    for (o,rs,kw,tag),A,B in R:
        a,b,w=combine(A,B);s=np.nanstd(b,0);c=common(a,s,draws(b))
        if not kw:
            print('\n'+tag,'ring weights',np.round(w,2),'pointings',A.shape[1]);
            for l,x,e in zip(ALL,a,s):print('  %.4f %6.2f +- %.2f  %5.1f'%(l,x,e,x/e))
        print('%-20s water pattern strength (2.679 line) %.2f +- %.2f nW/m2/sr'%(tag,*c))
        if o=='001':
            tell(a,b,tag)
            if not kw:
                Cv=np.diag(s**2);A0,B0=A,B
                for T in(5,8,12,15,20,25,30,40,60,100):r=solve(a,Cv,T);print('   T %3d chi2 %5.1f ortho/para %.2f'%(T,r[0],r[4]))
                for q in(1.,1.5,2.,2.5,3.,3.5):
                    x=min((lambda p:((a-p*((p@(a/s**2))/(p@(p/s**2))))**2/s**2).sum())(pattern(T,q/(1+q))) for T in TG);print('   ortho/para %.1f best chi2 %.1f'%(q,x))
                i=list(TG).index(solve(a,Cv)[1]);r=solve(a,Cv);print('   model',np.round(PO[i]*r[2]+PP[i]*r[3],1))
                P=pattern(8,.75);print('  same upper level: 2.646/2.696 %.2f +- %.2f (expected %.2f); 2.631/2.711 %.2f +- %.2f (expected %.2f)'%(a[1]/a[3],a[1]/a[3]*np.hypot(s[1]/a[1],s[3]/a[3]),P[1]/P[3],a[0]/a[4],a[0]/a[4]*np.hypot(s[0]/a[0],s[4]/a[4]),P[0]/P[4]))
                for n in range(3):a2,b2,_=combine(A[:,n:n+1],B[:,n:n+1]);tell(a2,b2,'pointing %d'%(n+1))
                for rr in([0,1],[2,3]):a2,b2,_=combine(A[rr],B[rr]);tell(a2,b2,'rings %s'%rr)
        else:       # plant Ceres-like water with a known ratio
            for q in(1.,3.):
                p=pattern(15.,q/(1+q));p=p/p[2]*17.25;L=[l*(1+V[o]/C) for l in ALL];A2=A.copy()
                for ir in range(4):
                    for n in range(A.shape[1]):
                        ww,D,S=load(o,n+1);S2=S[ir]+sum(x/NW(l)*gauss(ww,l,.00088) for x,l in zip(p,L));A2[ir,n]=fit(ww,D,S2,L)[0]
                a2,_,_=combine(A2,B);tell(a2,b,'%s + planted o/p %g, 15 K'%(tag,q))
