"""Pair 2 without any template: residual light after pair 1 (8 harmonics) and trends, folded on the period of pair 2, per group of years. TESS in % of the star's light; OGLE too"""
import sys,glob,re,numpy as np
N=sys.argv[1]; LIM=float(sys.argv[2]); sys.argv=['x',N]
import tess2 as T2,two
from multiprocessing import Pool
P=T2.P; NBB=50
def res(f):
    s=int(re.search(r'tc_\d+_(\d+)',f)[1]); t,F=T2.cut(f); u,i=np.unique(np.floor(t*24).astype(int),return_inverse=True); n=np.bincount(i)
    if len(u)<200: return None
    C=np.array([np.bincount(i,F[:,r,c]) for r in range(9) for c in range(9)]).T/n[:,None]; t=np.bincount(i,t)/n; k=n>=.5*np.median(n); t,C=t[k],C[k]; y,x=np.mgrid[:9,:9]-4; ap=(np.abs(x)<=1)&(np.abs(y)<=1); Y=C[:,ap.ravel()].sum(1); m=np.median(C,0); bg=np.median(C[:,(m<np.percentile(m,30))],1); g=np.abs(bg-np.median(bg)); k=g<4*1.4826*np.median(g)+3; t,C,Y=t[k],C[k],Y[k]
    if len(t)<200 or (C[:,ap.ravel()].std(0)==0).any(): return None
    out=C[:,((np.abs(x)>=3)|(np.abs(y)>=3)).ravel()]; out=out[:,out.std(0)>0]; out=out-out.mean(0); U=np.linalg.svd(out/out.std(0),full_matrices=False)[0][:,:4]; kn=np.arange(t[0],t[-1],1.5); H=np.clip(1-np.abs(t[:,None]-kn[None])/1.5,0,None); H=H[:,H.sum(0)>3]; ph=2*np.pi*t[:,None]*np.arange(1,9)/P[0]; M=np.c_[H,U,np.cos(ph),np.sin(ph)]; w=np.ones(len(t))
    for _ in range(8): c=np.linalg.lstsq(M*w[:,None],Y*w,rcond=1e-8)[0]; r=Y-M@c; sd=1.4826*np.median(np.abs(r)); w=1/(1+(r/2.5/sd)**2)
    return s,t,r/T2.F0/T2.AP*100,sd
if __name__=='__main__':
    with Pool(9) as p: Z=sorted([r for r in p.map(res,sorted(glob.glob(f'd/tc_{N}_*/*.fits'))) if r],key=lambda r:r[0])
    print('scatter e/s:',' '.join('S%d:%.1f'%(r[0],r[3]) for r in Z)); Z=[r for r in Z if .5<r[3]<LIM]
    def line(nm,t,v):
        b=np.floor(((t-6000)/P[1]%1)*NBB).astype(int); print(nm,' '.join('%3.0f'%np.median(v[b==i]) if (b==i).sum()>1 else '  .' for i in range(NBB)))
    a,b=T2.a,T2.b; print('phase*50        ',' '.join('%3d'%i for i in range(NBB))); t,y,e=two.ogle(N); r=-100*(1-10**(-.4*(y-two.at(a,t,P[0])))); yr=1995.8+t/365.25
    for lo,hi in ((2010,2011.6),(2011.6,2014.5),(2014.6,2018.6),(2018.6,2021),(2021.5,2025)): k=(yr>lo)&(yr<hi); line('OGLE %.1f-%.1f'%(lo,hi),t[k],r[k])
    for lo,hi in ((2018,2019),(2019,2019.7),(2020,2021),(2021,2021.7),(2022.8,2024),(2024.8,2025.4),(2025.4,2027)):
        q=[r for r in Z if lo<=1995.8+np.median(r[1])/365.25<hi]
        if q: line('TESS %.1f-%.1f (%d)'%(lo,hi,len(q)),np.concatenate([r[1] for r in q]),np.concatenate([r[2] for r in q]))
