"""The same orbit search on the Gaia positions of ordinary stars nearby (same scans, similar brightness), and planted/blank sets."""
import glob,numpy as np
from multiprocessing import Pool
from outer import *
def one(f):
    i=f.split('_')[-1][:-4]
    try:
        D=load(i,'d/ac');
        if len(D)<50:return None
        s=S(D);n=minimize(lambda q:s.lnl(None,abs(q[0])+1e-4),[.05],method='Nelder-Mead');b=None
        for P0 in(345.,365.,373.,390.):
            x,c=s.best(P0);
            if 330<x[0]<410 and(b is None or c<b[1]):b=(x,c)
        if b is None:return i,len(D),abs(n.x[0]),0.,0.,0.
        x,c=b;z,_,_=s.lin(x[:3],x[3]);return i,len(D),abs(n.x[0]),n.fun-c,elements(z)[0],x[0]
    except Exception as e:return None
if __name__=='__main__':
    with Pool(9) as p:R=[r for r in p.map(one,sorted(glob.glob('d/ac/*.csv')),1) if r]
    R.sort(key=lambda r:-r[3]);g=np.array([r[3] for r in R]);print('neighbours',len(R),'gain of an orbit of 330-410 d in -2lnL: median %.1f; AN Pup 176.2; highest:'%np.median(g))
    for r in R[:5]:print('  %s passes %d extra scatter without orbit %.3f mas, gain %.1f, half axis %.3f mas, P %.0f'%r)
    print('extra scatter without orbit, neighbours: median %.3f'%np.median([r[2] for r in R]))
