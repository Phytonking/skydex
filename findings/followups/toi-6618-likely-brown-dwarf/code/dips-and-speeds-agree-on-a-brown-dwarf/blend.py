"""Is there a second star in the spectra that stays still? It would widen the lines by f(1-f)D^2 when the main star is D km/s away from it. Measured in all pieces of all 12 spectra; stars of known light planted as a control"""
import csv,numpy as np,fer as F
from multiprocessing import Pool
Z,T,B,H=F.load(); R=list(csv.DictReader(open('fer.csv'))); v=np.array([float(r['v'])+float(r['zero']) for r in R]); true=np.array([float(r['v']) for r in R]); lam,G,c=F.lam,F.G,F.c
import orb; q=orb.base(T,.282,8.); D=2.062*q; D=D-0.; print('distance of the main star from rest (km/s):',np.round(D,2))
def widths(Z,v):
    A=np.array([F.shift(z,-a) for z,a in zip(Z,v)]); n=len(Z); O=np.zeros((n,len(F.CH))); E=O.copy()
    for i in range(n):
        t=np.median(np.delete(A,i,0),0); d1=np.gradient(t,G)/c; d2=np.gradient(d1,G)/c
        for j,a in enumerate(F.CH): k=(lam>=a)&(lam<a+F.W); x=np.linspace(-1,1,k.sum()); X=np.c_[t[k],t[k]*x,t[k]*x*x,d1[k],d2[k]/2]; z=np.linalg.lstsq(X,A[i][k],rcond=None)[0]; r=A[i][k]-X@z; O[i,j]=z[4]/z[0]; E[i,j]=r.std()*np.sqrt(2*np.linalg.inv(X.T@X)[4,4])
    q=O-np.median(O,0); sc=1.4826*np.median(np.abs(q-np.median(q,1)[:,None]),0); w=1/(E**2+np.maximum(sc**2-np.median(E,0)**2,0)); w[:,sc>4*np.median(sc)]=0; return (O*w).sum(1)/w.sum(1),1/np.sqrt(w.sum(1))
def slope(s,e):
    j=max(np.std(s)*.0,0); best=None
    for j in np.r_[0,np.geomspace(.02,2,25)]:
        W=1/(e**2+j*j); X=np.c_[np.ones(len(s)),D**2]; C=np.linalg.inv((X*W[:,None]).T@X); z=C@((X*W[:,None]).T@s); L=-.5*(((s-X@z)**2)*W).sum()+.5*np.log(W).sum()
        if best is None or L>best[0]: best=(L,z[1],np.sqrt(C[1,1]),j)
    return best[1:]
def job(f):
    if f==0: return f,*slope(*widths(Z,v)),widths(Z,v)[0],0.
    t=np.median([F.shift(z,-a) for z,a in zip(Z,v)],0); zero=np.array([float(r['zero']) for r in R]); Y=np.array([(1-f)*z+f*F.shift(t,a) for z,a in zip(Z,zero)]); v2=F.measure(Y,v,F.CH,F.W)[0]; y=v2-zero; X=np.c_[np.ones(12),D]; k=np.linalg.lstsq(X,y,rcond=None)[0][1]; s=widths(Y,v2); return f,*slope(*s),s[0],k
if __name__=='__main__':
    with Pool(7) as p: O=p.map(job,(0,.02,.05,.1,.15,.2,.3),chunksize=1)
    for f,b,e,j,s,k in O: print('light of a still star %.0f%%: line widening per D^2 = %.4f +- %.4f (expected about f(1-f) = %.3f), extra noise %.2f'%(100*f,b,e,f*(1-f),j)+('' if f==0 else '; the swing would shrink to %.3f of the real one'%k))
    print('widths (km2/s2):',np.round(O[0][4],2))
