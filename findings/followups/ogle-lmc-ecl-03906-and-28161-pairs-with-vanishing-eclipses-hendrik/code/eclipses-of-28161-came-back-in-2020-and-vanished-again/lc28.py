"""TESS light of 28161, 1-hour points, trends removed with pair 1 (8 harmonics) and both dips of pair 2 fitted at the same time. Saves d/lc28.npz (time, light without trends in % of the star, noise, sector)"""
import sys,glob,re,numpy as np
sys.argv=['x',sys.argv[1] if len(sys.argv)>1 else '28161']
import tess2 as T2,two
from multiprocessing import Pool
P=T2.P; N=T2.N
def res(f,plant=None):
    s=int(re.search(r'tc_\d+_(\d+)',f)[1]); t,F=T2.cut(f); u,i=np.unique(np.floor(t*24).astype(int),return_inverse=True); n=np.bincount(i)
    if len(u)<200: return None
    C=np.array([np.bincount(i,F[:,r,c]) for r in range(9) for c in range(9)]).T/n[:,None]; t=np.bincount(i,t)/n; k=n>=.5*np.median(n); t,C=t[k],C[k]; y,x=np.mgrid[:9,:9]-4; ap=(np.abs(x)<=1)&(np.abs(y)<=1); Y=C[:,ap.ravel()].sum(1); m=np.median(C,0); bg=np.median(C[:,(m<np.percentile(m,30))],1); g=np.abs(bg-np.median(bg)); k=g<4*1.4826*np.median(g)+3; t,C,Y=t[k],C[k],Y[k]
    if len(t)<200 or (C[:,ap.ravel()].std(0)==0).any(): return None
    if plant is not None: Y=Y-plant(t)*T2.F0*T2.AP
    out=C[:,((np.abs(x)>=3)|(np.abs(y)>=3)).ravel()]; out=out[:,out.std(0)>0]; out=out-out.mean(0); U=np.linalg.svd(out/out.std(0),full_matrices=False)[0][:,:4]; kn=np.arange(t[0],t[-1],1.5); H=np.clip(1-np.abs(t[:,None]-kn[None])/1.5,0,None); H=H[:,H.sum(0)>3]; ph=2*np.pi*t[:,None]*np.arange(1,9)/P[0]; X=np.c_[H,U]; M=np.c_[X,np.cos(ph),np.sin(ph)]; w=np.ones(len(t)); 
    for _ in range(12): c=np.linalg.lstsq(M*w[:,None],Y*w,rcond=1e-8)[0]; r=Y-M@c; sd=1.4826*np.median(np.abs(r)); w=1/(1+(r/2/sd)**2)
    return s,t,(Y-X@c[:X.shape[1]])/T2.F0/T2.AP*100,sd/T2.F0/T2.AP*100,(M@c-X@c[:X.shape[1]])/T2.F0/T2.AP*100
def load(plant=None):
    with Pool(9) as p: Z=sorted([r for r in p.starmap(res,[(f,plant) for f in sorted(glob.glob(f'd/tc_{N}_*/*.fits'))]) if r],key=lambda r:r[0])
    return [r for r in Z if .7<r[3]<4]
if __name__=='__main__':
    Z=load(); print(len(Z),'sectors',[r[0] for r in Z]); np.savez('d/lc28.npz',s=np.concatenate([np.full(len(r[1]),r[0]) for r in Z]),t=np.concatenate([r[1] for r in Z]),y=np.concatenate([r[2] for r in Z]),e=np.concatenate([np.full(len(r[1]),r[3]) for r in Z]),m=np.concatenate([r[4] for r in Z]))
