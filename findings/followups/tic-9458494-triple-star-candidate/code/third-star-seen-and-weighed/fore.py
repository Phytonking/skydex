"""Full model with smooth sampling: spectra + positions (Gaussian from redrawn data), ordinary masses for two stars of this brightness, eclipse times with the pull.  Three rounds of importance sampling."""
import sys;from dyn import *
import dyn
IDX=[1,2,3,4,5,6,7,9];B=np.load('outer.npy')[1:];M0=np.median(B[:,IDX],0);C0=np.cov(B[:,IDX].T)*1.;PR=(1.10,.10)
def lp(X,q):   # X: Gaussian part + dO, i1
    d=X[:,:8]-M0;I_=np.array([J.info(x) for x in q]);l=-.5*np.einsum('ij,jk,ik->i',d,np.linalg.inv(C0),d)-.5*((I_[:,0]-PR[0])/PR[1])**2-.5*((I_[:,2]-PR[0])/PR[1])**2;l[(abs(X[:,9])>3)|(abs(X[:,8])>10)]=-1e9;return l,I_
def run(a):
    s,mu,cv,pull,n=a;r=np.random.default_rng(s);X=np.empty((0,10))
    while len(X)<n:Y=r.standard_t(6,(4*n,10))@np.linalg.cholesky(cv).T+mu;e=np.hypot(Y[:,3],Y[:,4]);X=np.vstack([X,Y[(e<.6)&(abs(Y[:,7])<.5)&(abs(Y[:,9])<3)&(abs(Y[:,8])<10)]])[:n]
    q=np.tile(np.median(B,0),(n,1));q[:,IDX]=X[:,:8];l,I_=lp(X,q);o,_=sim(pack(q,np.radians(X[:,8]),np.radians(90+X[:,9])),pull=pull);c,t=chi(o);d=X-mu;g=np.log(1+np.einsum('ij,jk,ik->i',d,np.linalg.inv(cv),d)/6)*8.;return X,l-.5*c+g,c,o+t[0]+CYC[:,None]/100*t[1],I_,l
if __name__=='__main__':
    dyn.JE=1.2;pull=sys.argv[1]!='light';mu=np.r_[M0,0,0];cv=np.zeros((10,10));cv[:8,:8]=C0;cv[8,8]=16;cv[9,9]=2.
    yr_=2000+(T1+CYC*P1+2457000-2451544.5)/365.25
    with Pool(4) as p:
        for k in range(4):
            R=p.map(run,[(s+10*k,mu,cv,pull,260) for s in range(4)],chunksize=1);X,W,c=[np.concatenate([r[i] for r in R]) for i in(0,1,2)];W[~np.isfinite(W)]=-1e9;w=np.exp(W-W.max());T=1.
            while 1/((w/w.sum())**2).sum()<40 and T<30:T*=1.3;w=np.exp((W-W.max())/T)
            w/=w.sum();mu=w@X;cv=np.cov(X.T,aweights=w)*1.3+np.diag(np.diag(cv))*.02;print('round',k,'temper %.1f'%T,'best chi2 %.1f'%np.nanmin(c),flush=True)
    L=np.concatenate([r[3] for r in R],1);I_=np.vstack([r[4] for r in R]);l=np.concatenate([r[5] for r in R]);i=np.argmax(W);print('effective %.0f'%(1/(w**2).sum()),'best run: eclipse chi2 %.1f, rest %.1f'%(c[i],-2*l[i]))
    def q_(v):i=np.argsort(v);cs=np.cumsum(w[i]);return [round(float(v[i][min(np.searchsorted(cs,p),len(v)-1)]),2) for p in(.025,.16,.5,.84,.975)]
    for n,v in zip('KA Kpair KC h k T P2 cosi dO i1-90 e A B C gap'.split(),list(X.T)+[np.hypot(X[:,3],X[:,4])]+list(I_.T)):print(' ',n,q_(v))
    for cy in(-426,-303,0,51,55,64,101,103,105,107,109,111):k=list(CYC).index(cy);print('   cycle %d %.3f'%(cy,yr_[k]),q_(L[k]))
    np.savez('fore_%s.npz'%sys.argv[1],yr=yr_,L=np.array([q_(v) for v in L]),best=L[:,i])
