"""My own line strengths (Gaussian of free depth, fixed width and place, sloping continuum) in the lithium stars and their twins."""
import csv,numpy as np
C=299792.458
# vacuum wavelengths; every set is fitted with one scale per line, summed
LN={'Li':[6709.7],'Na D':[5891.58,5897.56],'K I':[7701.08],'Mg b':[5168.76,5174.13,5185.05],'Ca I':[6104.41,6123.91,6163.88,6440.86],'Ca II':[8500.35,8544.44,8664.52],'Ba II':[4555.31,4935.45,6143.41,6498.76],'Sr II':[4078.86,4216.71],'Al I':[3962.64],'O I 7774':[7774.08,7776.31,7777.53],'Fe I':[5270.96,5329.52,5372.99,5430.0,5447.4],'H alpha':[6564.61]}
FAKE=[5840.,5855.,5935.,6025.,6050.,6080.,6210.,6350.,6470.,6640.,6652.,6664.,6688.,6724.,6736.,6748.]
def ew(w,f,v,c,hw=11,core=3.2,s=.75):   # milli-angstrom
    s*=(c/6700)**0*(1.15 if c<5800 else 1);k=(abs(w-c)<hw)&(v>0)
    if k.sum()<12:return np.nan,np.nan
    x,y,q=w[k]-c,f[k],v[k].astype(float);g=np.exp(-.5*(x/s)**2);ok=np.ones(len(x),bool)
    for _ in range(3):
        A=np.c_[np.ones(len(x)),x,-g];W=np.sqrt(q*ok);p,*_=np.linalg.lstsq(A*W[:,None],y*W,rcond=None);r=(y-A@p)*np.sqrt(q);sd=max(1,1.4826*np.median(abs(r)));ok=(abs(r)<4*sd)|(abs(x)<core)
    Cv=np.linalg.pinv((A*W[:,None]).T@(A*W[:,None]));n=np.sqrt(2*np.pi)*s/p[0]*1000
    return p[2]*n,Cv[2,2]**.5*n*sd
def gband(w,f,v):   # CH at 4300: light missing against both sides
    m=lambda a,b:np.average(f[(w>a)&(w<b)&(v>0)],weights=v[(w>a)&(w<b)&(v>0)]);return 1-m(4297,4317)/(.5*m(4268,4282)+.5*m(4318,4333))
def star(t,vr,sh=0):
    w,f,v=np.load(f'd/sp/{t}.npy').astype(float);w=w/(1+(vr+sh)/C);o={}
    for n,L in LN.items():
        r=np.array([ew(w,f,v,c,hw=30 if n=='H alpha' else 11) for c in L]);o[n]=(r[:,0].sum(),(r[:,1]**2).sum()**.5)
    for i,c in enumerate(FAKE):o[f'fake{i}']=ew(w,f,v,c)
    try:o['CH']=(gband(w,f,v)*1000,0)
    except Exception:o['CH']=(np.nan,0)
    return o
if __name__=='__main__':
    import os
    from multiprocessing import Pool
    R=[r for r in csv.DictReader(open('pick.csv')) if os.path.exists(f"d/sp/{r['targetid']}.npy")]
    with Pool(9) as p:O=p.starmap(star,[(r['targetid'],float(r['vrad'])) for r in R],chunksize=20)
    K=list(O[0]);wr=csv.writer(open('lines.csv','w'));wr.writerow(['li_star','gaia','vrad','distance']+[x for k in K for x in(k,k+'_e')])
    for r,o in zip(R,O):wr.writerow([r['li_star'],r['gaia'],r['vrad'],r['distance']]+[round(float(x),1) for k in K for x in o[k]])
    print(len(R),'stars measured')
