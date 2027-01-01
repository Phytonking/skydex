"""Width and calcium of both spectrographs together at planet b's and c's periods: free phase, against all other periods, and with the slow part of the star taken out by the same spot model"""
import numpy as np
from multiprocessing import Pool
from gp import *
from act import get
def both(c):
    T=[];Y=[];I=[]
    for i in'he':
        t,y=get(i,c); k=np.isfinite(y); t,y=t[k],y[k]; l=np.array(['x' if i=='e' and z<2459500 else i for z in t])
        for q in set(l): y[l==q]-=y[l==q].mean()
        T.append(t);Y.append(y/y.std()*3);I+=list(l)
    t,y=np.concatenate(T),np.concatenate(Y); o=np.argsort(t); return t[o],y[o],np.full(len(t),.3),np.array(I)[o]
def job(c):
    d=both(c); t,y,e,I=d; X=design(t,I,pl=''); L,h=best(t,y,e,I,X); C=cho_factor(cov(t,e,I,h),lower=True); out=[f'{c}: {len(t)} nights, turn {np.exp(h[2]):.1f} d']
    def g(A): Z=np.c_[A,X]; CZ=cho_solve(C,Z); B=np.linalg.inv(Z.T@CZ); m=B@(CZ.T@y); n=A.shape[1]; return m[:n],np.sqrt(np.diag(B)[:n]),m[:n]@np.linalg.solve(B[:n,:n],m[:n])
    F=np.arange(1/15.,1/2.,1/(t[-1]-t[0])/5); S=np.array([g(np.c_[np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t)])[2] for f in F]); k=S.argmax(); out.append('   strongest 2-15 d: %.4f d (%.1f)'%(1/F[k],S[k]))
    for p in'bc': P,t0=PL[p]; a=2*np.pi*(t-t0)/P; m,s,x=g(np.c_[-np.sin(a),np.cos(a)]); near=abs(F*P-1)<.18; out.append(f'   {p}: in step with the speed {m[0]/s[0]:+.1f} sigma, quarter phase {m[1]/s[1]:+.1f} sigma, chi2 gain {x:.1f}; {np.mean(S[near]>=x):.3f} of nearby and {np.mean(S>=x):.3f} of all other periods do as well')
    return '\n'.join(out)
if __name__=='__main__':
    with Pool(2) as p: print('\n'.join(p.map(job,('width','S'))))
    # what a pure shift of 2 m/s does to the measured width: take the mean spectrum, move it, measure
    import csv
    for i in'he':
        R=[r for r in csv.DictReader(open(f'own_{i}.csv')) if float(r['e'])<3]; v=np.array([float(r['v']) for r in R]); w=np.array([float(r['width']) for r in R]); b=np.array([float(r['bjd']) for r in R]); k=b>2459500 if i=='e' else b>0; print(i,'width per m/s %.5f, width scatter %.4f, r %.2f'%(np.polyfit(v[k],w[k],1)[0],w[k].std(),np.corrcoef(v[k],w[k])[0,1]))
