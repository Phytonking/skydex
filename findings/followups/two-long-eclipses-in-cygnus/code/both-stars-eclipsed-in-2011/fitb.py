"""Star two: one flat dip with sloping sides, same timing in all filters, own depth per filter. PTF 2011, ASAS-SN 2016 to 2026, ZTF and Gaia 2018, ZTF 2023."""
import numpy as np,pandas as pd,warnings,multiprocessing as mp
from scipy.optimize import least_squares
from see import lcs
warnings.filterwarnings('ignore')
def data(asas=False):
    d=lcs('b');d=d[(d.s.str[0]!='A')|asas]
    p=pd.read_csv('d/b.ptf');p=p[(p.mag_autocorr>0)&(p.magerr_auto<.05)&(p.fid==2)];d=pd.concat([d,pd.DataFrame(dict(mjd=p.obsmjd,m=p.mag_autocorr-p.mag_autocorr.median(),e=p.magerr_auto,s='PR',c='P'))]);d['e']=np.hypot(d.e,.012);d['n']=np.floor(d.mjd*4)
    w=1/d.e**2;d['w']=w;d['wm']=w*d.m;d['wt']=w*d.mjd;g=d.groupby(['s','n'])[['w','wm','wt']].sum();return pd.DataFrame(dict(t=g.wt/g.w,m=g.wm/g.w,e=np.hypot(g.w**-.5,.012))).reset_index()
def dip(t,P,T,L,I):x=abs(((t-T)/P+.5)%1-.5)*P;return np.clip((L/2-x)/I,0,1)   # L = first to last contact, I = length of each side
def dep(x,m,e):  # best depth per filter; the level is the middle of the nights outside
    l=np.median(m[x==0]);w=x/e**2;return (w*(m-l)).sum()/(w*x).sum(),l
def chi(q,d,full=False):
    c=0;D={}
    for s,g in d.groupby('s'):
        x=dip(g.t.to_numpy(),*q);p=dep(x,g.m.to_numpy(),g.e.to_numpy()) if x.sum()>.1 else (0,np.median(g.m));r=(g.m-p[0]*x-p[1])/g.e;c+=np.minimum(r**2,16).sum();D[s]=p[0]
    return (c,D) if full else c
def chain(a):
    d,P0,seed,n=a;R=np.random.default_rng(seed);q=np.array([P0,58359.3,5.,1.]);l=-chi(q,d)/2;o=[]
    for i in range(n):
        y=q+R.normal(size=4)*[.12,.15,.25,.25]*R.choice([.3,1,2])
        if not(.05<y[3]<y[2]/2 and y[2]<9):continue
        v=-chi(y,d)/2
        if np.log(R.random())<v-l:q,l=y,v
        if i>1000:o.append([*q,l])
    return np.array(o)
if __name__=='__main__':
    d=data();B=None
    near=d[(abs(((d.t-58359.2)/877.9+.5)%1-.5)*877.9<25)]
    for nm,P0,dd in(('878 days, all',878.2,near),):
        C=np.concatenate(mp.Pool(8).map(chain,[(dd,P0,i,3500) for i in range(8)]));b=C[C[:,4].argmax()];pc=lambda a:'%.3f (%.3f to %.3f)'%tuple(np.percentile(a,[50,16,84]))
        print(nm,'P',pc(C[:,0]),'middle 2018',pc(C[:,1]),'length',pc(C[:,2]),'side',pc(C[:,3]),'flat',pc(C[:,2]-2*C[:,3]));c,D=chi(b[:4],dd,True);print('   best misfit %.1f for %d points; depth by filter'%(c,len(dd)),{k:round(float(v),3) for k,v in D.items()})
        from astropy.time import Time
        for k in(-3,-2,-1,0,1,2,3,4,5):t=C[:,1]+k*C[:,0];print('   eclipse %+d: %s +- %.2f d (MJD %.2f)'%(k,Time(np.median(t),format='mjd').iso[:16],t.std(),np.median(t)))
        np.savetxt('c_b.csv',C[::20],delimiter=',')
    full=data();P0,T0,L,I=b[:4];print('other periods, all light: misfit above the best');c0=chi((P0,T0,L,I),full)
    for n in range(1,13):
        # eclipses 3 and 2 cycles apart must both fit, so only whole fractions are possible
        P=P0/n;c=min(chi((P+dp,T0+dt,L,I),full) for dp in np.linspace(-.3,.3,7)/n for dt in(-.3,0,.3));print('   %.2f d: %.0f'%(P,c-c0),end=';')
    for P in(2*P0,3*P0):c=min(chi((P,T0+s+dt,L,I),full) for s in(0,-P0,P0) for dt in(-.3,0,.3));print('   one eclipse every %.1f d: %.0f'%(P,c-c0),end=';')
    print()
