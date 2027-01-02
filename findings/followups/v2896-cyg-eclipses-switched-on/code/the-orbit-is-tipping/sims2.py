"""As sims.py, without the two 30-minute sectors."""
import tilt,sims,sys
from tilt import *
G=[2,3,4,5,6,7]
def init():
    sims.init();idx=G;tilt.D=[tilt.D[i] for i in G]
    sims.TR={m:[v[i] for i in G] for m,v in sims.TR.items()};sims.LEFT=sims.LEFT[G];sims.PB={m:np.r_[p[:3],p[3:11][G],p[11:19][G],p[19]] for m,p in sims.PB.items()}
def fit(mode):
    k=6;lo=np.r_[[.1,.1,.05],[-20]*k,{'tilt':[60]*k+[0],'light':[-.3]*k+[60]}[mode]];hi=np.r_[[.45,.45,.95],[20]*k,{'tilt':[90]*k+[.6],'light':[.7]*k+[90]}[mode]];return 2*least_squares(lambda p:resid(p,mode,1,.3),sims.PB[mode].copy(),bounds=(lo,hi),x_scale='jac',max_nfev=25).cost
def sim(a):
    truth,seed=a;rng=np.random.default_rng(seed);pm=rng.permutation(6)
    for j,d in enumerate(tilt.D):d['Y']=sims.TR[truth][j]+rng.choice([-1,1])*np.roll(sims.LEFT[pm[j]],rng.integers(NBN))
    return fit('light')-fit('tilt')
if __name__=='__main__':
    with Pool(5,init) as p:
        x=np.array(p.map(sim,[(sys.argv[1],i) for i in range(40)],1));print('without the 30-minute sectors, fade made by %-5s: tilt fits better by median %.0f, lowest %.0f, highest %.0f (40 sets)'%(sys.argv[1],np.median(x),x.min(),x.max()),flush=True)
