"""Two-star separation. data(t) = A shifted by v1 + B shifted by v2 + small slope; A and B are free spectra (weak smoothing). chi2 for swings K1, K2 (K2>0 = opposite to the pulsating star)."""
import numpy as np,sys
from sp import *
LG=np.arange(np.log(8480.),np.log(8690.),9/C);NG=len(LG)
# Gaia DR4 astrometric orbit: P, e, T (from 2017.5); direction of the star's own orbit from the pulses; both written for the star's speed
ORB=dict(P=200.33,e=.56,T=-30.74,w=None)
def prep(O):
    o=[]
    for t,rv,er,f,w,y,e,b in O:
        m=(w>8484)&(w<8686);o.append((t,np.log(w[m]),y[m],e[m]))
    return o
def rows(lw,v):
    x=(lw-v/C-LG[0])/(LG[1]-LG[0]);i=np.floor(x).astype(int);f=x-i;ok=(i>=0)&(i<NG-1);return np.clip(i,0,NG-2),f,ok
def system(D,V,ridge=(0,300.),sm=(30.,30.)):
    """V: list over components of speeds per spectrum"""
    n=len(V);M=np.zeros((n*NG,n*NG));b=np.zeros(n*NG);yy=0
    for j,(t,lw,y,e) in enumerate(D):
        W=1/e**2;I=[];F=[];ok=np.ones(len(lw),bool)
        for c in range(n):i,f,k=rows(lw,V[c][j]);I+= [i+c*NG,i+1+c*NG];F+=[1-f,f];ok&=k
        W=W*ok;X=np.zeros((len(lw),n*NG));r=np.arange(len(lw))
        for i,f in zip(I,F):X[r,i]+=f
        u=(lw-lw.mean())/np.ptp(lw);Z=np.column_stack([0*u+1,u,u*u])*np.sqrt(W)[:,None];Q=np.linalg.qr(Z)[0];X=X*np.sqrt(W)[:,None];X-=Q@(Q.T@X);q=(y-1)*np.sqrt(W);q=q-Q@(Q.T@q);M+=X.T@X;b+=X.T@q;yy+=q@q
    d2=np.diff(np.eye(NG),2,axis=0);R=d2.T@d2
    for c in range(n):s=slice(c*NG,c*NG+NG);M[s,s]+=sm[c]*20*R+(ridge[c]+1)*np.eye(NG)
    a=np.linalg.solve(M,b);return yy-b@a,a.reshape(n,NG)
def wave(t,o):return kep(t,o['P'],o['e'],o['w'],o['T'],1.)
if __name__=='__main__':
    from scipy.optimize import least_squares
    O=load();D=prep(O);t=np.array([o[0] for o in O]);v=np.array([o[1] for o in O]);e=np.array([o[2] for o in O])
    f=lambda p:(kep(t,200.33,p[0],p[1],p[2],p[3])+p[4]-v)/np.hypot(e,1.);b=min((least_squares(f,[.55,w,T,30,33]) for w in(0,2,4) for T in(-60,-30,0)),key=lambda r:r.cost);print('speed orbit e %.3f w %.1f T %.1f K %.1f g %.1f chi2 %.1f'%(b.x[0],np.degrees(b.x[1])%360,*b.x[2:],2*b.cost))
