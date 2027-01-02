"""Nightly ASAS-SN light around each event, and a search of all ASAS-SN years (V and g) for other fadings."""
import numpy as np,pandas as pd
from astropy.time import Time
from ev import L,Z,asas
d8=lambda m:Time(m,format='mjd').iso[:10]
def night(k,step=1.,band='g'):
    s=asas(k,band)
    if s is None:return None
    # slow drift of each camera is left in; robust scatter per camera scales the errors
    o=[]
    for c,q in s.groupby('camera'):r=(q.rel-1)/q.er;o.append(q.assign(er=q.er*max(1,1.48*np.median(abs(r-np.median(r))))))
    s=pd.concat(o);s['n']=np.floor(s.mjd/step);w=1/s.er**2;s['w']=w;s['wf']=w*s.rel;s['wt']=w*s.mjd;g=s.groupby('n');a=g[['w','wf','wt']].sum();return pd.DataFrame(dict(mjd=a.wt/a.w,f=a.wf/a.w,e=a.w**-.5,n=g.size()))
EV=dict(f01=(59200,59320),f02=(60840,60930),f04=(60480,60680),f05=(58600,61400),f08=(59060,59240),f12=(59600,59960),f14=(60780,60860))
if __name__=='__main__':
    for k,i,_,_ in L:
        if k not in EV:continue
        a,b=EV[k];st={'f05':40.,'f04':4.,'f08':6.,'f12':4.,'f14':4.,'f02':3.}.get(k,1.);q=night(k,st);q=q[(q.mjd>a)&(q.mjd<b)];z=Z[(Z.gaia_dr4==int(i))&(Z['filter']=='g')];print('\n==',k,i)
        for r in q.itertuples():
            y=z[abs(z.mjd-r.mjd)<max(st/2,.6)].fade_mag;print('%s %.1f %.2f+-%.2f%s'%(d8(r.mjd),r.mjd,r.f,r.e,' Z%.2f'%(10**(-.4*y.median())) if len(y) else ''),end=' | ')
    print('\n\nother fadings, 10-day means at least 5 sigma and 12% down')
    for k,i,_,_ in L:
        for band in 'gV':
            q=night(k,10.,band)
            if q is None:continue
            m=q.f.rolling(41,center=True,min_periods=5).median();x=(m-q.f);b=q[(x/np.hypot(q.e,.03)>4)&(x>.12)&(q.n>=3)];print(k,band,len(q),'bins:',' '.join('%s(%.2f+-%.2f)'%(d8(r.mjd),r.f,r.e) for r in b.itertuples())[:900])
