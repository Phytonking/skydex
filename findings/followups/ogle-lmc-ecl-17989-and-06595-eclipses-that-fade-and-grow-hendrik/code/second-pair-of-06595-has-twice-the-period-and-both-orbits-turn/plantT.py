"""06595: eclipses of the fitted orbit planted into the TESS pixels a quarter cycle away; how much comes back?"""
import sys; sys.argv=['x','06595']
import glob,numpy as np,orb06 as O,lc28 as L,unseen as U
from multiprocessing import Pool
q=np.load('d/best06.npy')
def go(a):
    f,d=a; v=np.r_[q[0]+2*np.pi*d,q[1:]]; r=L.res(f,lambda t:-O.model(v,(t-9000)/365.25)/100); return (r[0],r[1],r[2]-r[4],r[3],d) if r and 8<r[3]<20 else None
if __name__=='__main__':
    F=sorted(glob.glob('d/tc_06595_*/*.fits')); D=(.18,.29)
    with Pool(9) as p: Z=[r for r in p.map(go,[(f,d) for d in D for f in F],chunksize=1) if r]
    for d in D:
        z=[r for r in Z if r[4]==d]; t,y=(np.concatenate([r[i] for r in z]) for i in (1,2)); s=np.concatenate([np.full(len(r[1]),r[3]) for r in z]); G=np.concatenate([np.full(len(r[1]),r[0]) for r in z]); k=np.abs(y)<200; print('planted at shift %.2f: found size %.2f+-%.2f; real eclipses %.2f'%(d,*U.size(t[k],y[k],s[k],G[k],q,d),U.size(t[k],y[k],s[k],G[k],q)[0]))
