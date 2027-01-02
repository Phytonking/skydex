"""Delay of the eclipses in the single Gaia brightness measurements (2014-2020) and the TESS blocks together: search for the period of a third star. Curve of brightness: mean TESS curve, with its own scale and a few slow waves for Gaia."""
import csv,pickle,sys,numpy as np
from multiprocessing import Pool
from times import har,T0
from lc import P
O=pickle.load(open('times.pkl','rb'));S58=[o for o in O if o[0]==58 and o[1]==1.5][0];S85=[o for o in O if o[0]==85 and o[1]==1.5][0]
c=(S58[8]/S58[8][0]+S85[8]/S85[8][0])/2
def gaia(b='g'):
    r=[x for x in csv.DictReader(open('d/nsvs/phot.csv')) if x[b+'_flux']];t=np.array([float(x[b+'_obs_time']) for x in r])-1802.5;f=np.array([float(x[b+'_flux']) for x in r]);e=np.array([float(x[b+'_flux_error']) for x in r]);m=np.median(f);o=np.argsort(t);return t[o],(f/m)[o],(e/m)[o]
# TESS blocks: absolute lateness = shift + middle of the mean eclipse (mean of both eclipses)
TB=np.concatenate([o[2] for o in(S58,S85)]);YB=np.concatenate([o[3]+(o[6]+o[7])/2 for o in(S58,S85)]);SB=np.full(len(TB),.10)
CM=(S58[6]+S58[7])/2     # the mean curve itself is late by this much
def curve(ph):return har(ph)@c
def dcurve(ph):return har(ph,True)@c
t,f,e=gaia()
def setup(dl):
    """linear pieces at lateness dl (min) for every Gaia visit"""
    ph=(t-T0-dl/1440)/P+ (CMM/1440/P);T=curve(ph);d=-dcurve(ph)/P/1440;a=2*np.pi*ph;return T,d,np.c_[np.ones(len(t)),T,np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a)]
CMM=((S58[6]+S58[7])+(S85[6]+S85[7]))/4
def fit(P2,e2=0.,jit=.004,nh=1,full=False,useT=True,useG=True,ok=None,it=6):
    """delay = start + period error + sin, cos at P2 (nh harmonics); weighted least squares, repeated"""
    def D(x):
        q=[np.ones(len(x)),(x-1500)/1000]
        if P2:
            for h in range(1,nh+1):q+=[np.sin(2*np.pi*h*x/P2),np.cos(2*np.pi*h*x/P2)]
        return np.array(q).T
    DG,DT=D(t),D(TB);n=DG.shape[1];p=np.zeros(n);sg=np.hypot(e,jit);ok=np.ones(len(t),bool) if ok is None else ok;sc=1.
    for _ in range(it):
        T,d,L=setup(DG@p);A=np.c_[L,(d*sc)[:,None]*DG];y=f.copy();W=1/sg*ok;rows=[];rhs=[]
        if useG:rows.append(A*W[:,None]);rhs.append(y*W)
        if useT:rows.append(np.c_[np.zeros((len(TB),L.shape[1])),DT]/SB[:,None]);rhs.append((YB-DT@p)/SB)
        R=np.concatenate(rows);r=np.concatenate(rhs);reg=np.zeros((n,R.shape[1]));reg[:,L.shape[1]:]=np.eye(n)*1e-3;z=np.linalg.lstsq(np.r_[R,reg],np.r_[r,np.zeros(n)],rcond=None)[0];s=z[L.shape[1]:];p=p+np.clip(s,-15,15);sc=z[1]
    T,d,L=setup(DG@p);l=np.linalg.lstsq(L*(ok/sg)[:,None],f*ok/sg,rcond=None)[0];rg=(f-L@l)/sg*ok;rt=(YB-DT@p)/SB;c2=(rg@rg if useG else 0)+(rt@rt if useT else 0)
    return (c2,p,rg,rt,l) if full else c2
if __name__=='__main__':
    print('Gaia visits',len(t),'in eclipse',(curve((t-T0)/P)<np.median(curve(np.linspace(0,1,500)))-.06).sum(),'mean curve late by %.2f min'%CMM)
    c0,p,rg,rt,l=fit(None,full=True);print('steady clock: chi2 %.1f (Gaia %.1f, TESS %.1f); scatter of Gaia %.4f'%(c0,rg@rg,rt@rt,(rg*np.hypot(e,.004)).std()))
    ok=abs(rg)<4*1.48*np.median(abs(rg));print('visits left out',(~ok).sum())
    G=1/np.arange(1/1500,1/15,1/20000.)
    for nm,kw in(('Gaia alone',dict(useT=False)),('TESS alone',dict(useG=False)),('both',{})):
        with Pool(8) as q:Z=np.array(q.starmap(fit,[(x,0.,.004,1,False,kw.get('useT',True),kw.get('useG',True),ok) for x in G],20))
        b=fit(None,ok=ok,**kw);o=[];
        for i in np.argsort(Z):
            if all(abs(1/G[i]-1/G[j])>1/2500 for j in o):o.append(i)
            if len(o)==10:break
        print(nm,'steady %.1f | best:'%b,'; '.join('%.2f d %.1f (size %.2f)'%(G[i],Z[i],np.hypot(*fit(G[i],ok=ok,full=True,**kw)[1][2:4])) for i in o));np.save('z_%s.npy'%nm.split()[0],np.c_[G,Z])
