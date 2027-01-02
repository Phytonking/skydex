"""Made-up eclipses of the eight sectors: the fade is caused by tilt, or by extra light; the real leftovers are slid in phase and dealt to other sectors with random signs."""
import tilt,sys
from tilt import *
def model(mode,p):R=resid(p,mode,0,.3,True);return [d['Y']-r for d,r in zip(tilt.D,R)]
def init():
    global TR,PB,LEFT,LEFT0
    tilt.D=data();Rr={(a[0],a[1],a[2],a[3]):p for a,c,p in pickle.load(open('tilt.pkl','rb'))};PB={m:Rr[(m,0,.3,0)] for m in('tilt','light')};TR={m:model(m,PB[m]) for m in PB};LEFT=resid(PB['tilt'],'tilt',0,.3,True)
def fit(mode,c=0):
    k=8;lo=np.r_[[.05,.05,.1],[-20]*k,{'tilt':[75]*k+[0],'light':[-.3]*k+[75]}[mode]];hi=np.r_[[.25,.25,.9],[20]*k,{'tilt':[90]*k+[.6],'light':[.7]*k+[90]}[mode]];r=least_squares(lambda p:resid(p,mode,c,.3),PB[mode].copy(),bounds=(lo,hi),x_scale='jac',max_nfev=40);return 2*r.cost,r.x
def sim(a):
    truth,seed=a;rng=np.random.default_rng(seed);pm=rng.permutation(8)
    for j,d in enumerate(tilt.D):d['Y']=TR[truth][j]+rng.choice([-1,1])*np.roll(LEFT[pm[j]],rng.integers(NBN))
    l,t=fit('light'),fit('tilt');return np.r_[l[0]-t[0],t[1][11:19]]
if __name__=='__main__':
    init();print('real: tilt fits better by %.0f'%(fit('light')[0]-fit('tilt')[0]));Y=np.array([x['t'] for x in data()])/365.25
    with Pool(4,init) as p:
        for tr in sys.argv[2:]:
            r=np.array(p.map(sim,[(tr,i) for i in range(int(sys.argv[1]))],1));x=r[:,0];s=np.array([np.polyfit(Y,q,1)[0] for q in r[:,1:]]);print('fade made by %-5s: tilt fits better by median %.0f, lowest %.0f, highest %.0f (%s sets)'%(tr,np.median(x),x.min(),x.max(),len(x)),'| rate found %.3f +- %.3f deg/yr'%(np.median(s),s.std()),flush=True)
