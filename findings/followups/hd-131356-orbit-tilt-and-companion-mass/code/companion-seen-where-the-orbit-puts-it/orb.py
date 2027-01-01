"""EN TrA: orbit from Gaia positions and Gaia's own 25 speeds; where the star and its companion should be on given dates."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9);KM=4.740470
d=reduce_epochs(list(csv.DictReader(open('d/EPOCH_ASTROMETRY'))))
V=np.array([(2010+float(r['obs_time_rv'])/365.25-2017.5,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in csv.DictReader(open('d/EPOCH_PARAMETERS_RVS_SINGLE')) if r['rv_validity_flag']=='true']).T
NA,NV=len(d['y']),V.shape[1]
OO=dict(P=(1488.0,8.7),e=(.32,.04),T=(49398.0-.5,32.),w=(162.7,6.9),K=(16.3,.7))      # Oomen et al. 2018; T in MJD
yr=lambda mjd:(mjd-57936.375)/365.25
def el(q,t):P=np.exp(q[0]);return P,q[1],kepler(2*np.pi*((t-q[2])/P%1),q[1])
def sky(q,t):
    """offset of the star's light from the centre of mass: east, north (mas), and distance direction (+ = further away)"""
    P,e,E=el(q,t);w,O,ci,a=q[3:7];X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);c,s,C,Z=np.cos(w),np.sin(w),np.cos(O),np.sin(O);si=np.sqrt(1-ci*ci)
    return a*((c*Z+s*C*ci)*X+(-s*Z+c*C*ci)*Y),a*((c*C-s*Z*ci)*X+(-s*C-c*Z*ci)*Y),a*si*(s*X+c*Y)
def speed(q,t):P,e,E=el(q,t);n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return q[7]*(np.cos(n+q[3])+e*np.cos(q[3]))
def ra(q,ia,JA):
    x,y,_=sky(q,d['t']);S,C=np.sin(d['psi']),np.cos(d['psi']);W=1/np.hypot(d['s'],JA);A=np.array([S,C,S*d['t'],C*d['t'],d['f']]).T*W[:,None];z=(d['y']-S*x-C*y)*W;A,z=A[ia],z[ia];p=np.linalg.lstsq(A,z,rcond=None)[0];ra.plx=p[4];return z-A@p
def rv(q,iv,JV,pp=None):
    W=1/np.hypot(V[2],JV);A=[np.ones(NV)]
    if pp:u=2*np.pi*V[0]*365.25/pp;A+=[np.cos(u),np.sin(u)]
    A=np.array(A).T*W[:,None];z=(V[1]-speed(q,V[0]))*W;A,z=A[iv],z[iv];return z-A@np.linalg.lstsq(A,z,rcond=None)[0]
def pub(q):
    P=np.exp(q[0]);n=round((yr(OO['T'][0])-q[2])/P);dT=(q[2]+n*P-yr(OO['T'][0]))*365.25;dw=(np.degrees(q[3])-OO['w'][0]+180)%360-180
    return np.array([(P*365.25-OO['P'][0])/OO['P'][1],(q[1]-OO['e'][0])/OO['e'][1],dT/OO['T'][1],dw/OO['w'][1],(q[7]-OO['K'][0])/OO['K'][1]])
XS=[.02,.05,.1,.2,.2,.1,.05,.5];LO=[.5,0,-9,-20,-20,-.999,0,0];HI=[2.5,.9,9,20,20,.999,9,90]
def fit(use,q0,ia,iv,JA,JV,pp=None):
    f=lambda q:np.concatenate(([ra(q,ia,JA)] if 'a' in use else [])+([rv(q,iv,JV,pp)] if 'v' in use else [])+([pub(q)] if 'o' in use else []))
    r=least_squares(f,q0,x_scale=XS,bounds=(LO,HI),max_nfev=200);return 2*r.cost,r.x
def best(use,S,ia,iv,JA,JV,pp=None):return min((fit(use,s,ia,iv,JA,JV,pp) for s in S),key=lambda r:r[0])
S0=[[np.log(1488/365.25),.3,T,w,O,-.7,1.,17] for T in(-1,1) for w in(0,1.5,2.8,4.5) for O in(0,1.5,3,4.5)]
def jit(f,n,g):
    for j in g:
        if (f(j)**2).sum()<n:return j
    return j
if __name__=='__main__':
    ia,iv=np.arange(NA),np.arange(NV);print('positions',NA,'speeds',NV);JA,JV=.05,4.
    for _ in range(3):
        c,q=best('avo',S0 if _==0 else [q],ia,iv,JA,JV);JA=jit(lambda j:ra(q,ia,j),NA-12,np.geomspace(.005,1,150));JV=jit(lambda j:rv(q,iv,j),NV-3,np.linspace(0,12,121))
    print('extra noise %.3f mas, %.1f km/s'%(JA,JV))
    def show(n,c,x,u):print('%-26s chi2 %.1f P %.0f e %.3f w %.1f T(MJD) %.0f K %.2f'%(n,c,np.exp(x[0])*365.25,x[1],np.degrees(x[3])%360,57936.375+365.25*x[2],x[7]),'tilt %.1f node %.1f a %.3f plx %.3f'%(np.degrees(np.arccos(x[5])),np.degrees(x[4])%360,x[6],ra.plx) if 'a' in u else '')
    for u in('a','v','o','av','ao','avo'):
        c,x=best(u,[q]+(S0 if u=='a' else S0[::4]),ia,iv,JA,JV);ra(x,ia,JA);show(u,c,x,u)
    # pulsation in the speeds
    b=[]
    for p in np.linspace(25,90,1300):b.append(((rv(q,iv,JV,p)**2).sum(),p))
    print('speeds with a pulsation added: best',sorted(b)[:3],'without',(rv(q,iv,JV)**2).sum())
    np.savez('orb.npz',q=q,JA=JA,JV=JV);print('q',q)
    for m in(56786.2,56813.1,58900,59000,59100,59200,59300,59400,59500):x,y,z=sky(q,yr(m));print(m,'star from centre of mass E %.2f N %.2f mas = %.2f at %.0f deg, line of sight %.2f'%(x,y,np.hypot(x,y),np.degrees(np.arctan2(x,y))%360,z))
