"""No assumption about line shapes: for each pair of speeds the two spectra are solved for freely (steps of 0.7 A), shared by all dates. Misfit on a grid of K1 and K2."""
import numpy as np,rv as R
from multiprocessing import Pool
G=np.arange(8472,8693,.7); LG=np.log(G); n=len(G); C0=R.C0
def lin(w,v,X):
    x=(np.log(w/(1+v/C0))-LG[0]); f=np.interp(np.log(w)-np.log1p(v/C0),LG,np.arange(n)); i=np.clip(f.astype(int),0,n-2); f=f-i; M=np.zeros((len(w),n)); r=np.arange(len(w)); M[r,i]=1-f; M[r,i+1]=f; return M
CONT=[]
for i in R.ALL: # level taken from the best line model
    q=R.BEST; m=(1-q[6])*R.prof(R.W[i],q[2]+q[0]*R.S0[i],q[3:6],q[7],q[9],q[10])+q[6]*R.prof(R.W[i],q[2]-q[1]*R.S0[i],q[3:6],q[8],q[9],q[10]); X=R.B[i]*(1-m)[:,None]/R.E[i][:,None]; c=np.linalg.lstsq(X,R.Y[i]/R.E[i],rcond=None)[0]; CONT.append(R.B[i]@c)
def chi(k):
    k1,k2=k; N=np.zeros((2*n,2*n)); b=np.zeros(2*n); yy=0
    for i in R.ALL:
        w=1/(R.E[i]*.61)*CONT[i]; y=(1-R.Y[i]/CONT[i])*w; y=np.clip(y,-6,6+8); M=np.c_[lin(R.W[i],k1*R.S0[i],0),lin(R.W[i],-k2*R.S0[i],0)]*w[:,None]; N+=M.T@M; b+=M.T@y; yy+=y@y
    D=np.diff(np.eye(n),2,axis=0); S=D.T@D*30+np.eye(n)*3; N[:n,:n]+=S; N[n:,n:]+=S; return yy-b@np.linalg.solve(N,b)
if __name__=='__main__':
    A=np.arange(36,60,3.); J=[(a,b) for a in A for b in A]+[(0,0)]
    with Pool(9) as p: v=np.array(p.map(chi,J,chunksize=1))
    Z=v[:-1].reshape(len(A),-1); i,j=np.unravel_index(Z.argmin(),Z.shape); X=np.array([[1,a,b,a*a,b*b,a*b] for a,b in J[:-1]]); k=v[:-1]<Z.min()+60; c=np.linalg.lstsq(X[k],v[:-1][k],rcond=None)[0]; H=np.array([[2*c[3],c[5]],[c[5],2*c[4]]]); s=np.linalg.solve(H,-c[1:3]); print('grid minimum at K1 %d K2 %d; curve through it: K1 %.1f K2 %.1f, 1-sigma %.1f %.1f; no motion worse by %.0f'%(A[i],A[j],*s,*np.sqrt(np.diag(np.linalg.inv(H/2))),v[-1]-Z.min())); print(np.round(Z-Z.min()))
