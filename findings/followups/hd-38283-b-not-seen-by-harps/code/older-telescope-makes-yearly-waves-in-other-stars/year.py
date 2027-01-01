"""Do other AAT stars show a one-year wave? 36 stars of Laliotis et al. 2023, nightly means, known planets fitted as Kepler orbits, slow trend free"""
import csv,numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
from base import *
def rows(f): return [l.rstrip('\n').split('\t') for l in open(f)][4:]
POS={r[0].strip():(float(r[2]),float(r[3])) for r in rows('entry/lal1.tsv') if len(r)>3 and r[2].strip()}
SIG={}
for r in rows('entry/lal4.tsv'):
    if len(r)>5 and r[2].strip() and r[3].strip() and 'FP' not in r[5] and 'S' not in r[5].split('/')[0][:0]: SIG.setdefault(r[0].strip(),[]).append((float(r[2]),float(r[3]),float(r[4] or 0),r[5].strip()))
DAT={};HAR={}
for r in rows('entry/lal.tsv'):
    if len(r)>4 and r[4].strip()=='HARPS-Pre': HAR.setdefault(r[0].strip(),[]).append([float(x) for x in r[1:4]])
    if len(r)>4 and r[4].strip()=='UCLES': DAT.setdefault(r[0].strip(),[]).append([float(x) for x in r[1:4]])
def kep(t,P,tp,e,w,K):
    M=2*np.pi*((t-tp)/P%1); E=M+e*np.sin(M)
    for _ in range(30): E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return K*(np.cos(n+w)+e*np.cos(w))
def clean(t,v,e,S):
    """take out the published planets (P, K, e as a start; time and angle searched)"""
    S=[s for s in S if s[1]>2 and s[0]<2*(t[-1]-t[0]) and abs(s[0]-365)>40]; r=v-np.median(v); p=[]
    for it in range(2):
        for i,(P,K,ec,_) in enumerate(sorted(S,key=lambda s:-s[1])):
            if it: r=r+kep(t,*p[i])
            b=None
            for tp in np.linspace(0,1,8,endpoint=False):
                for w in(0,1.6,3.1,4.7):
                    f=lambda q:np.r_[(r-kep(t,P*(1+q[0]/100),t[0]+q[1]*P,np.clip(q[2],0,.95),q[3],q[4])-q[5]-q[6]*(t-t.mean())/1e3)/np.hypot(e,3)]
                    o=least_squares(f,[0,tp,min(ec,.9),w,K,0,0],loss='soft_l1',max_nfev=60)
                    if b is None or o.cost<b.cost: b=o
            q=b.x; z=(P*(1+q[0]/100),t[0]+q[1]*P,np.clip(q[2],0,.95),q[3],q[4]); r=r-kep(t,*z); p=p+[z] if not it else p[:i]+[z]+p[i+1:]
    return r,len(S)
def star(a):
    h,H=a; d=np.array(sorted((HAR if H else DAT)[h])).T; return one(h,*nightly(*d,c=.1 if H else .6),*POS[h],SIG.get(h,[]))
def one(h,t,v,e,ra,de,S):
    if len(t)<25: return None
    r,ns=clean(t,v,e,S); k=abs(r-np.median(r))<6*1.4826*np.median(abs(r-np.median(r))); t,r,e=t[k],r[k],e[k]; x=(t-t.mean())/2000; T=np.c_[np.ones(len(t)),x,x*x]; j=jit(T,r,e); s=np.hypot(e,j)
    def amp(P): a=2*np.pi*(t-2451545)/P; m,B=wls(np.c_[np.sin(a),np.cos(a),T],r,s); c=m[:2]@np.linalg.solve(B[:2,:2],m[:2]); return np.hypot(*m[:2]),np.sqrt(np.trace(B[:2,:2])/2),c,np.degrees(np.arctan2(m[0],m[1]))%360
    A,eA,c,ph=amp(YR); F=[amp(1/f)[2] for f in np.linspace(1/900,1/150,400) if abs(f*YR-1)>.12]; b=berv(t,ra,de); m,B=wls(np.c_[b,T],r,s); am=airmass(t,ra,de)[0]
    return h,len(t),ns,r.std(),A,eA,c,np.mean(np.array(F)>=c),ph/360*12,np.ptp(b)/2,m[0],B[0,0]**.5,am.max()
if __name__=='__main__':
    t,v,e=aat(); J=[(h,0) for h in DAT]+[(h,1) for h in DAT if h in HAR]
    with Pool(9) as p: Z=p.map(star,J,chunksize=1)
    R=[r for a,r in zip(J,Z) if r and not a[1]]; H={r[0]:r for a,r in zip(J,Z) if r and a[1]}; bad=[r[0] for r in R if r[3]>20]; R=[r for r in R if r[3]<20]
    X=one('HD38283',t,v,e,RA,DE,[]); o=csv.writer(open('year.csv','w'),lineterminator='\n'); o.writerow('star,nights,planets_removed,scatter,year_ms,error,chi2_gain,share_other_periods,peak_month,earth_speed_range,slope,slope_error,max_airmass,harps_nights,harps_year_ms,harps_error'.split(','))
    for r in [X]+sorted(R,key=lambda r:-r[6]):
        h=H.get(r[0]); h=h if h and h[3]<20 else None; o.writerow([r[0]]+[round(float(x),3) for x in r[1:]]+([h[1],round(h[4],2),round(h[5],2)] if h else ['','','']))
        print('%-9s %3d nights, %d planets out, scatter %4.1f | year %.1f+-%.1f m/s (chi2 %.0f, other periods %.3f), peak month %.1f | Earth +-%.0f km/s, slope %+.3f+-%.3f m/s per km/s, max airmass %.1f'%r,'| HARPS %d nights %.1f+-%.1f, peak month %.1f'%(h[1],h[4],h[5],h[8]) if h else '')
    R=np.array([r[1:] for r in R]); sl=R[:,9]; print('planet fit failed, left out:',bad); print(len(R),'stars; yearly wave median %.1f, largest %.1f m/s; over 4 sigma: %d; slopes: median %.3f, largest size %.3f'%(np.median(R[:,3]),R[:,3].max(),(R[:,3]/R[:,4]>4).sum(),np.median(sl),abs(sl).max()))
    # HD 38283: season against air mass
    a=airmass(t,RA,DE)[0]; b=berv(t,RA,DE); x=(t-t.mean())/2000
    for nm,A in(('air mass',np.c_[a,np.ones(len(t)),x]),('Earth speed',np.c_[b,np.ones(len(t)),x]),('both',np.c_[a,b,np.ones(len(t)),x])): j=jit(A,v,e); m,B=wls(A,v,np.hypot(e,j)); print('HD 38283 speeds against',nm,': ',', '.join('%.2f+-%.2f'%(m[i],B[i,i]**.5) for i in range(A.shape[1]-2)),'| extra error %.1f m/s'%j)
    print('ecliptic latitude',SkyCoord(RA,DE,unit='deg').transform_to(GeocentricTrueEcliptic()).lat.deg)
