"""TYC 3666-1106-1: how well does the light fix the light share of star 2? Share held in Gaia G, all else free. Also the share from the spectra (line strength of each star)."""
import numpy as np,multiprocessing as mp
from scipy.optimize import least_squares
from two import mk
def job(a):
    l,seed=a;s=mk('s03');b=np.genfromtxt('c_s03.csv',delimiter=',')[0][1:];R=np.random.default_rng(seed);lo,hi=s.bounds();j=s.names.index('l2_GG');fr=[i for i in range(len(b)) if i!=j];x=b.copy();x[10:]=np.clip(l+R.normal(0,.02,len(x)-10),.05,.9);x[6]=R.uniform(.04,.12);x[7]=R.uniform(.04,.13);x[8]=R.uniform(.04,.16);sc=np.array([.05,.3,.005,.005,.3,.3,.01,.01,.01,.05]+[.02]*len(s.B))
    def f(y):q=b.copy();q[fr]=y;q[j]=l;return np.r_[s.res(q),(q[9]-1)/.1]
    r=least_squares(f,np.clip(x,lo+1e-6,hi-1e-6)[fr],bounds=(lo[fr],hi[fr]),x_scale=sc[fr],max_nfev=40,diff_step=1e-5);q=b.copy();q[fr]=r.x;q[j]=l;return l,2*r.cost,q
if __name__=='__main__':
    LS=(.2,.25,.3,.35,.4,.43,.46,.49,.52,.56,.6)
    with mp.Pool(8) as po:R=po.map(job,[(l,i) for l in LS for i in range(6)],chunksize=1)
    s=mk('s03');o=[]
    for l in LS:
        _,c,q=min((r for r in R if r[0]==l),key=lambda r:r[1]);o.append(np.r_[l,c,q]);u=np.linspace(-15,15,1201);d=[-2.5*np.log10(1-s.loss(q,x+u,'GG',l).max()) for x in(q[1],s.conj2(q))];print('share %.2f misfit %.1f r1 %.4f r2 %.4f sum %.4f tilt %.2f dilA %.2f  ASAS-SN g share %.3f BP %.3f RP %.3f depths %.3f %.3f'%(l,c,q[6],q[7],q[6]+q[7],np.degrees(np.arccos(q[8])),q[9],q[s.names.index('l2_Ag')],q[s.names.index('l2_GB')],q[s.names.index('l2_GR')],*d))
    np.savetxt('c_share.csv',o,delimiter=',')
