"""Was the light lower in the four exposures inside the predicted dip than in the two after it? Error = the same number for other stars of like brightness."""
import numpy as np
z=np.load('d/stamps.npz');F=np.load('d/phot.npz')['F'];G=z['G'];L=list(z['ID']);chip=z['chip'];xy=z['xy'][:,0];t,m=L.index('2051293014985318528'),L.index('2051293014978866816')
import phot
def diff(lc,W):return lc@W
W=np.array([-.25]*4+[.5]*2)          # after minus in = positive for a dip
def run(a,i,dm=.6,rad=None,show=False):
    lf=np.log(F[:,a]);k=(abs(G[:,2]-G[i,2])<dm)&(chip==chip[i])&np.isfinite(lf).all(1);k[[t,m]]=False;ix=np.where(k)[0]
    l=lf-lf.mean(1)[:,None];d=(xy-xy[i])/2000;A=np.c_[np.ones(len(ix)),d[ix]];ok=np.ones(len(ix),bool)
    for _ in range(6):
        p=np.linalg.lstsq(A[ok],l[ix][ok],rcond=None)[0];r=l[ix]-A@p;s=1.48*np.median(abs(r[ok]),0);ok=(abs(r)<4*s).all(1)
    me=l[i]-p[0];c=r@W;sc=1.48*np.median(abs(c-np.median(c)));return me@W,sc,c,me,s,len(ix),ok.sum()
if __name__=='__main__':
    for nm,i in(('KIC 2437595',t),('cluster member',m)):
        for a,(r,l) in enumerate(phot.AP):
            for dm in(.4,.8):
                v,sc,c,me,s,n,g=run(a,i,dm);print('%-15s r %2d px, stars within %.1f mag: %3d (%d kept) after minus in %+.3f%% +- %.3f%% (std of kept-ish %.3f) single exposures %s scatter %s'%(nm,r,dm,n,g,100*v,100*sc,100*np.std(c[abs(c)<5*sc]),np.round(100*me,2),np.round(100*s,2)))
