"""The published speeds: one and two planets, aliases, and whether the second signal keeps its beat"""
import csv,numpy as np
from scipy.optimize import minimize
R=[r for r in csv.DictReader(open('entry/spectra.csv')) if r['usable']=='1']; t=np.array([float(r['bjd_tdb'])-2459600 for r in R]); v=np.array([float(r['velocity_km_s']) for r in R])*1000; e=np.array([float(r['error']) for r in R])*1000; b=np.array([float(r['bisector']) for r in R])*1000; w=np.array([float(r['line_width']) for r in R])*1000; l=np.array([float(r['line_list_velocity_km_s']) for r in R])*1000; sn=np.array([float(r['snr']) for r in R]); pr=np.array([r['programme'] for r in R]); l-=np.median(l); v=v-np.median(v); w-=np.median(w)
P1=1.91266
def cs(P): a=2*np.pi*t/P; return np.c_[np.cos(a),np.sin(a)]
def lnL(y,X,s0=3.):
    best=None
    for s in np.geomspace(.3,20,40):
        W=1/(e**2+s*s); b=np.linalg.solve((X*W[:,None]).T@X,(X*W[:,None]).T@y); r=y-X@b; L=-.5*(r*r*W).sum()+.5*np.log(W).sum()
        if best is None or L>best[0]: best=(L,s,b)
    return best
def season(): 
    g=np.r_[0,np.cumsum(np.diff(t)>90)]; return g
if __name__=='__main__':
    g=season(); print('runs:',[(round(t[g==i].min(),1),round(t[g==i].max(),1),int((g==i).sum())) for i in range(g.max()+1)]); print('programmes',{p:int((pr==p).sum()) for p in set(pr)})
    O=np.ones((len(t),1)); base=np.c_[O,cs(P1)]
    for nm,y in (('speed',v),('line-list speed',l),('bisector',b),('line width',w)):
        L0=lnL(y,O); L1=lnL(y,base); f=1/np.arange(1/60.,1/1.02,-1)if 0 else np.arange(1/60,.98,1/4000.); A=[lnL(y,np.c_[base,cs(1/x)])[0] for x in f]; i=np.argsort(A)[::-1]; out=[]
        for k in i:
            if all(abs(f[k]-x)>.004 for x,_ in out): out.append((f[k],A[k]))
            if len(out)==7: break
        print(nm,'scatter %.1f'%y.std(),'| inner planet gains %.1f'%(L1[0]-L0[0]),'| next:',' '.join('%.3f d (+%.1f)'%(1/x,a-L1[0]) for x,a in out))
