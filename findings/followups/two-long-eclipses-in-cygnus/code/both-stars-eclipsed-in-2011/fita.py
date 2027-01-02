"""Star one: one dip shape for the main eclipses of 2011 (Pan-STARRS), 2017-18 (Gaia) and 2024 (ZTF)."""
import numpy as np,pandas as pd,warnings,multiprocessing as mp
from astropy.time import Time
import fitb;from fitb import chi
from see import lcs
warnings.filterwarnings('ignore')
def data():
    d=lcs('a');d=d[d.s.isin(['Zg','Zr','GG','GB','GR'])].copy();d['e']=np.hypot(d.e,.015);d['n']=np.floor(d.mjd);w=1/d.e**2;d['w']=w;d['wm']=w*d.m;d['wt']=w*d.mjd;g=d.groupby(['s','n'])[['w','wm','wt']].sum();d=pd.DataFrame(dict(t=g.wt/g.w,m=g.wm/g.w,e=np.hypot(g.w**-.5,.015))).reset_index();return d[~((d.t>57100)&(d.t<57160))]   # without the other eclipse of April 2015
def ll(q,d,ps1):
    l=-chi(q,d)/2
    if ps1:x=fitb.dip(np.array([55696.6]),*q)[0];l-=.5*((x*.37-.353)/.04)**2   # depth in z between that of ZTF red (0.40) and Gaia red (0.36), +-0.04
    return l
def chain(a):
    d,seed,ps1=a;R=np.random.default_rng(seed);q=np.array([2430.,60544.5,52.,12.]);l=ll(q,d,ps1);o=[]
    for i in range(3000):
        y=q+R.normal(size=4)*[2,.5,1,1]*R.choice([.3,1,2])
        if not(1<y[3]<y[2]/2 and y[2]<80):continue
        v=ll(y,d,ps1)
        if np.log(R.random())<v-l:q,l=y,v
        if i>800:o.append([*q,l])
    return np.array(o)
if __name__=='__main__':
    d=data();P0=2430;d=d[abs(((d.t-60544.5)/P0+.5)%1-.5)*P0<90];pc=lambda a:'%.2f (%.2f to %.2f)'%tuple(np.percentile(a,[50,16,84]))
    with mp.Pool(8) as po:
        for nm,f in(('without 2011',False),('with 2011',True)):
            C=np.concatenate(po.map(chain,[(d,i,f) for i in range(8)]));b=C[C[:,4].argmax()];c,D=chi(b[:4],d,True);print(nm,'P',pc(C[:,0]),'middle 2024',pc(C[:,1]),'length',pc(C[:,2]),'side',pc(C[:,3]),'misfit %.0f for %d nights'%(c,len(d)),{k:round(float(v),2) for k,v in D.items()})
            x=np.array([fitb.dip(np.array([55696.6]),*q[:4])[0] for q in C[::10]]);print('   share of solutions with the star in eclipse on 15 May 2011: %.2f, at least 80%% deep: %.2f'%((x>0).mean(),(x>.8).mean()))
    for k in(-2,-1,0,1):t=C[:,1]+k*C[:,0];print('   main eclipse',Time(np.median(t),format='mjd').iso[:10],'+- %.1f d'%t.std())
    for k in(1,2):t=57128.6+k*C[:,0];print('   other eclipse, seen on one Gaia visit 16 April 2015, again near',Time(np.median(t),format='mjd').iso[:10])
