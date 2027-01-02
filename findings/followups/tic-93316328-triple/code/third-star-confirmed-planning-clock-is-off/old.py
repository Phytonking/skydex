"""Clock of the eclipses from ASAS-3 (2003-2009) and the Harvard plates (1890-1989), with the ASAS-SN curve shape and a free size."""
import numpy as np,pandas as pd
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from seas import *
t,f,c=asas('g');B=blocks(t);k=np.bincount(B)[B]>=40;B=np.unique(B[k],return_inverse=True)[1];sh,CO,*_=fit(t[k],f[k],c[k],B,lambda t:T0)
g=np.linspace(0,1,4001);TM=-2.5/np.log(10)*(four(g)@CO);TM-=np.median(TM)
i1=np.argmax(np.where(abs((g+.5)%1-.5)<.1,TM,-9));PH0=(g[i1]+.5)%1-.5
def tmpl(ph):return np.interp((ph+PH0)%1,g,TM)
def asas3():
    o=[];ds=0
    for l in open('d/asas3.txt'):
        if l.startswith('#dataset'):ds+=1
        if l.startswith('#') or not l.strip():continue
        v=l.split()
        if v[11] in 'ABC':o.append((float(v[0])-7000+.0007+0,float(v[3]),float(v[8]),ds))
    o=np.array(o);return o[:,0],o[:,1],np.full(len(o),'ASAS3'),.045*np.ones(len(o))
def dasch():
    k=pd.read_csv('d/dasch.csv',low_memory=False);k=k[(k.magcal_magdep<50)&(k.magcal_local_rms<.3)&(k.time_accuracy_days<.02)];k=k[abs(k.magcal_magdep-12.85)<1.2];k=k[k.groupby('series').series.transform('size')>=15]
    S=SkyCoord(293.467889,15.940829,unit='deg');L=EarthLocation.from_geodetic(-71.1,42.4);T=Time(k.date_jd.to_numpy(),format='jd',scale='utc',location=L);bj=(T.tdb+T.light_travel_time(S)).jd-2457000
    return bj,k.magcal_magdep.to_numpy(),k.series.to_numpy().astype(str),k.magcal_local_rms.to_numpy()
def like(t,m,c,w,s,P=P0):
    """robust misfit and size of the curve for a shift of s minutes; one level per series"""
    x=tmpl((t-T0-s/1440)/P);u_,ci=np.unique(c,return_inverse=True);W=np.ones(len(t));e=w
    for _ in range(6):
        ww=(W/e)**2;n=np.bincount(ci,ww);xm=x-(np.bincount(ci,ww*x)/n)[ci];mm=m-(np.bincount(ci,ww*m)/n)[ci];a=(ww*xm*mm).sum()/(ww*xm*xm).sum();z=(mm-a*xm)/e;W=1/np.sqrt(1+(z/2.5)**2)
    return 6.25*np.log1p((z/2.5)**2).sum(),a
def scan(t,m,c,w,S,P=P0):
    r=np.array([like(t,m,c,w,s,P) for s in S]);return r[:,0],r[:,1]
S=np.arange(-371,371.1,3.)
def era(nm,d,edges,rng):
    t,m,c,w=d;o=[]
    for lo,hi in zip(edges[:-1],edges[1:]):
        k=(t>=lo)&(t<hi)
        if k.sum()<25:continue
        T=(t[k],m[k],c[k],w[k]);L,a=scan(*T,S);ok=a>0;i=np.argmin(np.where(ok,L,1e9));FS=S[i]+np.arange(-9,9.1,.5);l2,a2=scan(*T,FS);j=l2.argmin();far=(abs((S-FS[j]+185.7)%371.4-185.7)>60)&ok
        b=[]
        for q in range(60):
            J=rng.integers(0,k.sum(),k.sum());FF=FS[j]+np.arange(-40,40.1,2.);l,_=scan(*[v[J] for v in T],FF);b.append(FF[l.argmin()])
        y=2014.94+t[k].mean()/365.25;o.append((nm,t[k].mean(),y,FS[j],np.std(b),a2[j],L[far].min()-l2[j],k.sum()));print('%s %.1f n %4d shift %+7.1f +- %.1f min (or %+.1f) size %.2f, next best clock worse by %.1f'%(nm,y,k.sum(),FS[j],np.std(b),FS[j]-np.sign(FS[j])*P0*720,a2[j],L[far].min()-l2[j]),flush=True)
    return o
if __name__=='__main__':
    R=np.random.default_rng(3);print('curve: primary depth %.2f mag secondary %.2f'%(tmpl(0.)-TM.min(),tmpl(.5)-TM.min()))
    yr=lambda y:(y-2014.94)*365.25
    o=era('ASAS3',asas3(),yr(np.array([2003,2005,2007,2010])),R)+era('DASCH',dasch(),yr(np.array([1888,1905,1920,1930,1935,1940,1945,1950,1960,1977,1991])),R)
    pd.DataFrame(o,columns='survey,btjd,year,shift_min,err_min,size,gap,n'.split(',')).to_csv('c_old.csv',index=False,float_format='%.3f')
