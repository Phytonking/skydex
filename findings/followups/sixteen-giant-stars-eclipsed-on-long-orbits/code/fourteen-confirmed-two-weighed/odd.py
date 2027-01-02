"""HD 60075: what is the second set of lines? One-star spectrum solved along the orbit, then the gain of a second star for every swing K2 (negative = same way as star 1). HD 104466 and an invented single star as controls."""
import numpy as np,pandas as pd,warnings
from scipy.optimize import least_squares,minimize_scalar
import sp;from sp import *
warnings.filterwarnings('ignore')
def load(k):
    if k=='s01':return spectra(k)
    sp.times=lambda k:pd.read_csv(f'd/{k}.EPOCH_PARAMETERS_RVS_SINGLE').assign(t=lambda r:r.obs_time_rv+r.obs_time_bary_corr/8.64e13-1802.5,v=lambda r:r.radial_velocity,kind='SINGLE');return sp.spectra(k)
def orbit(t,v,s,P0,T0):
    b=None
    for ec in(-.5,0,.5):
        for es in(-.5,0,.5):
            for K in(20,-20):
                f=lambda q:(q[5]+q[4]*orb(q,t)-v)/s;r=least_squares(f,[P0,T0,ec,es,K,np.median(v)],bounds=([P0-3,T0-25,-.9,-.9,-60,-90],[P0+3,T0+25,.9,.9,60,90]),loss='soft_l1',x_scale=[.5,2,.1,.1,3,1]);b=r if b is None or r.cost<b.cost else b
    q=b.x;return q,np.std(f(q)*s)
if __name__=='__main__':
    for k,P0,T0 in(('s01',531.3,1198.),('s02',330.05,1593.6)):
        r,X,W,dv=load(k);t=r.t.to_numpy();n=X.shape[1];F=np.fft.rfft(X,axis=1);kk=np.arange(F.shape[1]);ok=(kk>=4)&(kk<=300);F=F[:,ok];kk=kk[ok];ph=lambda v:np.exp(-2j*np.pi*np.outer(np.atleast_1d(v)/dv,kk)/n);w=W[:,None]
        # own speeds: each spectrum against the sum of the others, repeated
        v=r.v.to_numpy()-np.median(r.v)
        for _ in range(6):
            A=ph(v);T=(w*np.conj(A)*F).sum(0);N=W.sum()
            nv=[]
            for i in range(len(v)):
                Ti=(T-W[i]*np.conj(A[i])*F[i])/(N-W[i]);g=v[i]+np.linspace(-6,6,241);c=np.real(ph(g)@(np.conj(F[i])*Ti));j=np.clip(c.argmax(),1,239);d=(c[j-1]-c[j+1])/(2*(c[j-1]-2*c[j]+c[j+1]));nv.append(g[j]+d*(g[1]-g[0]))
            v=np.array(nv)
        q,sc=orbit(t,v,.3,P0,T0);q2,s2_=orbit(t,r.v.to_numpy(),.3,P0,T0);print(k,len(t),'spectra. Own speeds: P %.2f T %.2f e %.3f w %.1f K %.2f scatter %.2f'%(q[0],q[1],np.hypot(q[2],q[3]),np.degrees(np.arctan2(q[3],q[2])),q[4],sc),'| Gaia listed: P %.2f e %.3f K %.2f scatter %.2f'%(q2[0],np.hypot(q2[2],q2[3]),q2[4],s2_))
        np.savetxt(f'c_v_{k}.csv',np.c_[t,v],delimiter=',',fmt='%.4f')
        G=orb(q,t)
        def solve(K1,K2,F,reg=.01):
            A1,A2=ph(K1*G),ph(-K2*G);R=reg*W.sum();a=(w*abs(A1)**2).sum(0)+R;d=(w*abs(A2)**2).sum(0)+R;b=(w*np.conj(A1)*A2).sum(0);p=(w*np.conj(A1)*F).sum(0);z=(w*np.conj(A2)*F).sum(0);D=a*d-abs(b)**2;x=(d*p-b*z)/D;y=(a*z-np.conj(b)*p)/D;return (w*abs(F-x*A1-y*A2)**2).sum()
        def one(K,F):A=ph(K*G);T=(w*np.conj(A)*F).sum(0)/W.sum();return (w*abs(F-A*T)**2).sum(),T
        KS=np.arange(5,45,.5)*np.sign(q[4]);c=[one(K,F)[0] for K in KS];K1=KS[np.argmin(c)];c1,T=one(K1,F);sc=c1/F.size;print('   one star: best K %.1f, misfit per point against noise %.2f'%(K1,sc*2/n*1.))
        R=np.random.default_rng(1);Fa=ph(K1*G)*T+np.sqrt(sc/2/W)[:,None]*(R.normal(size=F.shape)+1j*R.normal(size=F.shape))
        for nm,f in(('real',F),('invented single star',Fa)):
            c0=one(K1,f)[0]
            o=[]
            for K2 in np.arange(-50,51,5.)*np.sign(K1):o.append(min((solve(a*np.sign(K1),K2,f),a) for a in np.arange(abs(K1)-4,abs(K1)+6,1.)))
            print('   ',nm,'K2, gain, best K1:',' '.join('%+d:%.0f(%.0f)'%(K2,(c0-a)/sc,b) for K2,(a,b) in zip(np.arange(-50,51,5),o)))
