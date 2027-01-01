"""Pulsation clock with many waves. Light averaged over 1.5 h. Planted swings go into the light first, then every wave is searched again from nothing."""
import numpy as np,sys,time;import lc;from lc import *;from timing import base,delay,PER,S;from multiprocessing import Pool
def prep(col='PDCSAP_FLUX'):
    t,y,q=load(col);m=abs(phase(t))>.75*DUR;t,y=t[m],y[m];i=np.round(t/.0204337/3).astype(int);u,ix,n=np.unique(i,return_inverse=True,return_counts=True);T=np.bincount(ix,t)/n;Y=np.bincount(ix,y)/n;k=n>=2;return T[k],Y[k]
def find(t,y,N,f0=.15,f1=7.):
    fr=[];r=y.copy();B=10;dt=.0613
    while len(fr)<N:
        for _ in range(B):
            i=np.round((t-t[0])/dt).astype(int);n=2**18;g=np.zeros(n);np.add.at(g,i,r);A=abs(np.fft.rfft(g));f=np.fft.rfftfreq(n,dt);k=(f>f0)&(f<f1);f,A=f[k],A[k];j=A.argmax();x=f[j];a,b,c=A[j-1],A[j],A[min(j+1,len(A)-1)];x+=.5*(a-c)/(a-2*b+c)*(f[1]-f[0]);fr.append(x);M=design(t,[x]);r=r-M@np.linalg.lstsq(M,r,rcond=None)[0]
        for _ in range(2):
            M=design(t,fr);p=np.linalg.lstsq(M,y,rcond=None)[0];n=len(fr);x=t-t.mean();D=2*np.pi*x[:,None]*(M[:,:n]*p[n:]-M[:,n:]*p[:n]);J=np.hstack([M,D]);J0=np.linalg.norm(J,axis=0);J=J/J0;G=J.T@J;G[np.diag_indices(3*n)]+=1e-7;q=np.linalg.solve(G,J.T@y)/J0;fr=list(np.array(fr)+np.clip(q[2*n:],-5e-5,5e-5))
        M=design(t,fr);p=np.linalg.lstsq(M,y,rcond=None)[0];r=y-M@p
    return np.array(fr),p,r
def shifted(t,fr,p,r,am,ph,per=P):
    tau=am*np.cos(2*np.pi*(t-T0)/per-ph)/S;A=2*np.pi*np.outer(t-tau-t.mean(),fr);return np.hstack([np.cos(A),np.sin(A)])@p+r
def one(a):
    N,am,ph,per,col=a;t,y=prep(col)
    if am:
        fr,p,r=find(t,y,150);y=shifted(t,fr,p,r,am,ph,per)
    fr,p,r=find(t,y,N);Q,dL=base(t,y,fr);b,e=delay(t,y,Q,dL,per);o=np.array([delay(t,y,Q,dL,x)[0] for x in PER]) if not am else None;return a,b,e,o,r.std()
if __name__=='__main__':
    t,y=prep();print(len(t),'points')
    J=[(N,0,0,P,'PDCSAP_FLUX') for N in(60,100,150,200)]+[(150,0,0,P,'SAP_FLUX')]+[(150,60,0,P,'PDCSAP_FLUX'),(150,120,0,P,'PDCSAP_FLUX'),(150,60,np.pi/2,P,'PDCSAP_FLUX')]
    with Pool(6) as p:
        for a,b,e,o,s in p.imap(one,J,chunksize=1):
            print('%d waves, %s, planted %g s phase %.1f: delay cos %+.0f sin %+.0f s, formal %.0f, left-over %.0f ppm'%(a[0],a[4],a[1],a[2],*b,e[0],s),'' if o is None else '; other periods scatter %.0f (cos) %.0f (sin), largest %.0f'%(o[:,0].std(),o[:,1].std(),np.hypot(*o.T).max()),flush=True)
            if a[0]==150 and a[1]==0 and a[4][0]=='P':np.savetxt('other.csv',np.c_[PER,o],fmt='%.2f,%.1f,%.1f',header='trial period d,delay cos s,delay sin s',comments='')
