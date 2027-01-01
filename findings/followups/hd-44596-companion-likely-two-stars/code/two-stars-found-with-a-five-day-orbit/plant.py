"""Made-up spectra on the real dates with the real noise level: with and without the fainter star. Same free fit as for the real data, started at three wrong places for the swing of the fainter star."""
import fast
from fast import *
from multiprocessing import Pool
O=load();D=prep(O);t=np.array([o[0] for o in O]);P0=np.load('p0.npy')
def job(a):
    fb,s=a;rng=np.random.default_rng(s);S=Spec(D,t);_,f,_=chi(P0,S,True);va,vb,vc=speeds(P0,t)
    y=np.zeros(N)
    for j,(lw,W,Q,q) in enumerate(S.D):
        u=(f[0]*np.interp(lw-vb[j]/C,*TA)+f[1]*np.interp(lw-vc[j]/C,*TB))*W;u-=Q@(Q.T@u);i,a_,c_=S.R[j];r=q-u;y+=np.bincount(i,a_*r,N)+np.bincount(i+1,c_*r,N)
    A=cho_solve(S.L,y);DD=[]
    for j,(tt,lw,_,e) in enumerate(D):
        m=1+np.interp(lw-va[j]/C,G2,A)+f[0]*np.interp(lw-vb[j]/C,*TA)+fb*np.interp(lw-vc[j]/C,*TB);DD.append((tt,lw,m+e*SC**.5*rng.standard_normal(len(e)),e))
    S=Spec(DD,t);b=None
    for kb in(60,84,108):
        p=P0.copy();p[6]=kb;p,(x,h,_)=fit(S,p,prior=PR)
        if b is None or x<b[0]:b=(x,h,p)
    # same without the fainter star
    x,h,p=b;va,vb,vc=speeds(p,t);S.star(va);_,g=S.pair(vb,vb+9000.,TA,TA);g1=S.pair(vb,vc,TA,TB)[1];return fb,s,round(h[0],3),round(h[1],3),round(p[6],1),round(p[3],1),round(p[10],1),round((g1-g)/SC,1)
if __name__=='__main__':
    S=Spec(D,t);va,vb,vc=speeds(P0,t);S.star(va);print('real data: the fainter star improves the fit by %.0f'%((S.pair(vb,vc,TA,TB)[1]-S.pair(vb,vb+9000.,TA,TA)[1])/SC))
    print('planted share b, seed | share a, share b, Kb, K1, K2, gain of the fainter star')
    with Pool(9) as q:
        for o in q.imap(job,[(f,s) for s in range(9) for f in(0.,.052)],chunksize=1):print(*o,flush=True)
