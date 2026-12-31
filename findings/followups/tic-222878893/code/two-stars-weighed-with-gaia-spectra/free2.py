"""Bias test of free.py with made-up spectra, and the real data with changes to the method."""
import sys,numpy as np,rv as R,free as F
from multiprocessing import Pool
A=np.arange(38,60,5.); J=[(a,b) for a in A for b in A]; n=F.n
def mk(k,k1,k2):
    r=np.random.default_rng(k); q=R.BEST; o=[]
    for i in R.ALL: o.append(1-(1-q[6])*R.prof(R.W[i],q[2]+k1*R.S0[i],q[3:6],q[7],q[9],q[10])-q[6]*R.prof(R.W[i],q[2]-k2*R.S0[i],q[3:6],q[8],q[9],q[10])+r.normal(0,1,len(R.W[i]))*R.E[i]*R.CH[i])
    return o
def sol(a):
    tag,Y,cont,lam,ridge,static,clip,lo,hi,sel=a; N=[np.zeros(((2+static)*n,)*2) for _ in J]; b=[np.zeros((2+static)*n) for _ in J]; yy=0
    D=np.diff(np.eye(n),2,axis=0); S=D.T@D*lam+np.eye(n)*ridge
    for i in sel:
        g=(R.W[i]>lo)&(R.W[i]<hi); w=(cont[i]/(R.E[i]*.61))[g]; ww=R.W[i][g]; y=(1-Y[i][g]/cont[i][g])*w; c=np.abs(y)<clip
        w=w*c; y=y*c; Z=[F.lin(ww,0,0)]*static; B=R.B[i][g]*w[:,None]; Q=np.linalg.qr(B)[0]; y=y-Q@(Q.T@y); yy+=y@y
        for k,(k1,k2) in enumerate(J):
            M=np.concatenate([F.lin(ww,k1*R.S0[i],0),F.lin(ww,-k2*R.S0[i],0)]+Z,1)*w[:,None]; M=M-Q@(Q.T@M); N[k]+=M.T@M; b[k]+=M.T@y
    v=[]
    for k in range(len(J)):
        X=N[k]
        for s in range(2+static): X[s*n:s*n+n,s*n:s*n+n]+=S
        v.append(yy-b[k]@np.linalg.solve(X,b[k]))
    v=np.array(v); JJ=np.array(J); k=v<np.sort(v)[12]; X=np.c_[np.ones(len(JJ)),JJ-48.,(JJ-48.)**2,np.prod(JJ-48.,1)]; c=np.linalg.lstsq(X[k],v[k],rcond=None)[0]; H=np.array([[2*c[3],c[5]],[c[5],2*c[4]]]); return tag,48+np.linalg.solve(H,-c[1:3]),JJ[v.argmin()]
ONE=[np.ones(len(w)) for w in R.W]; C=F.CONT; a=R.ALL
if __name__=='__main__':
    d=(30,3,0,14,8470,8700)
    T=[('real, as free.py + level free',R.Y,C,*d,a),('real, smoother x10',R.Y,C,300,3,0,14,8470,8700,a),('real, stronger ridge',R.Y,C,30,30,0,14,8470,8700,a),('real, fixed third spectrum',R.Y,C,30,3,1,14,8470,8700,a),('real, clip 4',R.Y,C,30,3,0,4,8470,8700,a),('real, 8490-8560',R.Y,C,30,3,0,14,8490,8560,a),('real, 8640-8690',R.Y,C,30,3,0,14,8640,8690,a),('real, even dates',R.Y,C,*d,a[::2]),('real, odd dates',R.Y,C,*d,a[1::2])]
    T+=[('made-up 44.7/49.6',mk(k,44.7,49.6),ONE,*d,a) for k in range(5)]+[('made-up 49/42',mk(k+50,49,42),ONE,*d,a) for k in range(4)]
    T=T[:9] if sys.argv[1]=='real' else T[9:]
    with Pool(9) as p: O=p.map(sol,T,chunksize=1)
    for t,s,g in O: print('%-32s'%t,np.round(s,1),g)
