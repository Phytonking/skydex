"""Made-up eclipses: the fade is caused by tilt, or by extra light; the real leftovers are slid in phase and dealt to other sectors with random signs. Does the test tell the two apart?"""
import tilt
from tilt import *
def model(mode,p):
    R=resid(p,mode,0,.3,True);return [d['Y']-r for d,r in zip(tilt.D,R)]
def init():
    global TR,PB,LEFT
    tilt.D=data();Rr={(a[0],a[1],a[2],a[3]):p for a,c,p in pickle.load(open('tilt.pkl','rb'))};PB={m:Rr[(m,1,.3,2.5)] for m in('tilt','light')};TR={m:model(m,PB[m]) for m in PB};LEFT=resid(PB['tilt'],'tilt',1,.3,True)
def fit(mode):
    k=8;p0=PB[mode].copy();lo=np.r_[[.1,.1,.05],[-20]*k,{'tilt':[60]*k+[0],'light':[-.3]*k+[60]}[mode]];hi=np.r_[[.45,.45,.95],[20]*k,{'tilt':[90]*k+[.6],'light':[.7]*k+[90]}[mode]];r=least_squares(lambda p:resid(p,mode,1,.3),p0,bounds=(lo,hi),x_scale='jac',max_nfev=25);return 2*r.cost
def sim(a):
    truth,seed=a;rng=np.random.default_rng(seed);pm=rng.permutation(8)
    for j,d in enumerate(tilt.D):d['Y']=TR[truth][j]+rng.choice([-1,1])*np.roll(LEFT[pm[j]],rng.integers(NBN))
    return fit('light')-fit('tilt')
if __name__=='__main__':
    init();print('real: tilt fits better by %.0f'%(fit('light')-fit('tilt')))
    with Pool(8,init) as p:
        for tr in sys.argv[1:] or('light','tilt'):
            x=np.array(p.map(sim,[(tr,i) for i in range(54)],1));print('fade made by %-5s: tilt fits better by median %.0f, lowest %.0f, highest %.0f (54 sets)'%(tr,np.median(x),x.min(),x.max()),flush=True)
