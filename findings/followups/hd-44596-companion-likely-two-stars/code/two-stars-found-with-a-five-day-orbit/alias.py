"""The second best period (4.69 d, Gaia's 63-day scan rhythm) fitted as fully as the best one."""
from fast import *
from multiprocessing import Pool
O=load();D=prep(O);t=np.array([o[0] for o in O]);P0=np.load('p0.npy')
def job(P):
    S=Spec(D,t);b=min((chi(np.r_[P0[:4],P+dp,P0[5:7],T,P0[8:]],S,prior=PR),P+dp,T) for dp in np.arange(-.006,.0061,.002) for T in np.arange(0,P,.35));p,(x,f,g)=fit(S,np.r_[P0[:4],b[1],P0[5:7],b[2],P0[8:]],prior=PR);return P,'P %.4f chi2 %.0f shares %.3f %.3f'%(p[4],x,*f)
if __name__=='__main__':
    with Pool(4) as q:
        for o in q.imap(job,[5.0653,4.6883,5.508,2.527]):print(*o,flush=True)
