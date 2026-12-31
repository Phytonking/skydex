"""Size of both pairs' eclipses in every TESS sector, in % of the OGLE shape. Sizes are lost light in electrons/s, so neighbours do not matter. A small common clock shift per pair is scanned over groups of years.
python3 tess2.py 28161 [plant pair-1 size, pair-2 size]"""
import sys,glob,re,numpy as np,two
from astropy.io import fits
from multiprocessing import Pool
N=sys.argv[1]; PL=[float(x) for x in sys.argv[2:4]] or [0,0]; s0=two.S[N]; P=s0['P']; a,b=two.shapes(N); F0=10**(.4*(20.44-s0['G'])); AP=.75; fa,fb=1-10**(-.4*a),1-10**(-.4*b)
SH=np.arange(-.05,.0501,.005)
def cut(f):
    d=fits.open(f)[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0); return t[ok]+7000,F[ok]
def one(f):
    s=int(re.search(r'tc_\d+_(\d+)',f)[1]); t,F=cut(f); u,i=np.unique(np.floor(t*24).astype(int),return_inverse=True); n=np.bincount(i)
    if len(u)<200: return None
    C=np.array([np.bincount(i,F[:,r,c]) for r in range(9) for c in range(9)]).T/n[:,None]; t=np.bincount(i,t)/n; k=n>=.5*np.median(n); t,C=t[k],C[k]
    y,x=np.mgrid[:9,:9]-4; ap=(np.abs(x)<=1)&(np.abs(y)<=1); Y=C[:,ap.ravel()].sum(1)-F0*AP*(PL[0]*two.at(fa,t,P[0],.25*P[0])+PL[1]*two.at(fb,t,P[1],.2*P[1])); m=np.median(C,0); bg=np.median(C[:,(m<np.percentile(m,30))],1)
    k=np.abs(bg-np.median(bg))<4*1.4826*np.median(np.abs(bg-np.median(bg)))+3; t,C,Y=t[k],C[k],Y[k]
    if len(t)<200 or (C[:,ap.ravel()].std(0)==0).any(): return None
    out=C[:,((np.abs(x)>=3)|(np.abs(y)>=3)).ravel()]; out=out[:,out.std(0)>0]; out=out-out.mean(0); U=np.linalg.svd(out/out.std(0),full_matrices=False)[0][:,:3]
    kn=np.arange(t[0],t[-1],1.3); H=np.clip(1-np.abs(t[:,None]-kn[None])/1.3,0,None); H=H[:,H.sum(0)>3]; X=np.c_[H,U]
    def fit(da,db,free=False):
        A=np.array([np.cos(2*np.pi*j*t/P[0]) for j in range(1,9)]+[np.sin(2*np.pi*j*t/P[0]) for j in range(1,9)]).T if free else -F0*AP*two.at(fa,t,P[0],da)[:,None]; M=np.c_[X,A,-F0*AP*two.at(fb,t,P[1],db)]; w=np.ones(len(t))
        for _ in range(6): c=np.linalg.lstsq(M*w[:,None],Y*w,rcond=1e-8)[0]; r=Y-M@c; sd=1.4826*np.median(np.abs(r)); w=1/np.sqrt(1+(r/2/sd)**2)
        return c[X.shape[1]],c[-1],sd,(2*4*(np.sqrt(1+(r/2/sd)**2)-1)).sum()
    q=(.25*P[0],.2*P[1]) if max(PL) else (0,0); base=(fit(q[0],0)[0],fit(0,q[1])[1],fit(0,0)[2]); g=np.random.default_rng(s)
    WA=[fit(d*P[0],0)[0] for d in g.uniform(.17,.33,12)]; WB=[fit(0,d*P[1])[1] for d in np.r_[g.uniform(.1,.35,8),g.uniform(.55,.9,8)]]; sc=[fit(0,q[1]+d*P[1])[1] for d in SH]; sa=[fit(q[0]+d*P[0],0)[0] for d in SH]; fr=fit(0,q[1],True)[1]
    return (s,1995.8+np.median(t)/365.25,len(t),base[0],np.std(WA),base[1],np.std(WB),base[2],np.mean(WB),fr),sc,sa
if __name__=='__main__':
    with Pool(9) as p: Z=sorted([r for r in p.map(one,sorted(glob.glob(f'd/tc_{N}_*/*.fits')),chunksize=1) if r],key=lambda r:r[0][0])
    R=np.array([r[0] for r in Z]); SB=np.array([r[1] for r in Z]); SA=np.array([r[2] for r in Z]); md=np.median(R[:,7]); k=(R[:,7]<2*md)&(R[:,7]>.3*md); print(N,'planted',PL,'full light %.0f e/s, scatter %.2f; sectors kept %d of %d'%(F0,md,k.sum(),len(R)))
    if not max(PL): np.savetxt(f'tess_{N}.csv',R,fmt='%.4f',delimiter=',',header='sector,year,n,pair1,err1,pair2,err2,scatter,wrong2,pair2_free1',comments='')
    for r in R[k]: 
        if not max(PL): print('  S%02d %.2f pair1 %4.0f+-%2.0f pair2 %4.0f+-%2.0f (free pair 1: %.0f)'%(r[0],r[1],*100*r[3:7],100*r[9]))
    R,SB,SA=R[k],SB[k],SA[k]
    for lo,hi in ((2018,2019),(2019,2019.7),(2020,2021),(2021,2021.7),(2022.8,2024),(2024.8,2025.4),(2025.4,2027)):
        q=(R[:,1]>=lo)&(R[:,1]<hi)
        if q.sum()<2: continue
        o=[]
        for j,S in ((3,SA),(5,SB)): v,e=R[q,j],R[q,j+1]; w=1/(e**2+.0025); W=(w[:,None]*S[q]).sum(0)/w.sum(); i=W.argmax(); o+=[100*(w*v).sum()/w.sum(),100*max(w.sum()**-.5,v.std(ddof=1)/q.sum()**.5),100*W[i],SH[i]]
        print('years %.1f-%.1f, %d sectors: pair 1 %.0f+-%.0f%% (best %.0f%% at shift %+.3f) | pair 2 %.0f+-%.0f%% (best %.0f%% at %+.3f), wrong clock %.0f%%'%(lo,hi,q.sum(),*o,100*R[q,8].mean()))
