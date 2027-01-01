"""One orbit for Gaia's positions, Gaia's single speeds and the Kepler dips. The dip is either the star in front (sg=+1) or the companion in front (sg=-1)."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9)
S={'2677':('2128520920714120192',237.787237,196.97103),'5833':('2131133948754549376',440.171272,470.35369)}
yr=lambda jd:(jd-2457936.875)/365.25
class Star:
    def __init__(s,n):
        g,P,t0=S[n];s.n=n;s.P=P/365.25;s.P0=P;s.t0=t0+2454833;s.td=yr(s.t0)
        s.d=reduce_epochs(list(csv.DictReader(open('d/EPOCH_ASTROMETRY-%s.zip'%g))))
        R=[r for r in csv.DictReader(open('d/EPOCH_PARAMETERS_RVS_SINGLE-%s.zip'%g)) if r['rv_validity_flag']=='true']
        V=np.array([(float(r['obs_time_rv'])+2455197.5,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in R]);s.V=V[abs(V[:,1])<200];s.JA=.02
    def tp(s,e,w):                     # star nearest to us: nu+w=270 deg, at the dip
        nu=1.5*np.pi-w;E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2));return s.td-s.P*(E-e*np.sin(E))/(2*np.pi)
    def sky(s,q,t):
        """q: h=e cos w, k=e sin w (w for star in front at the dip), node, cos i, size; east, north"""
        h,k,O,ci,a=q[:5];e=np.hypot(h,k);w=np.arctan2(k,h);E=kepler(2*np.pi*((t-s.tp(e,w))/s.P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);c,z,C,Z=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
        return a*((c*Z+z*C*ci)*X+(-z*Z+c*C*ci)*Y),a*((c*C-z*Z*ci)*X+(-z*C-c*Z*ci)*Y)
    def shape(s,q,t):
        """speed curve for K=1 (away from us is +), star in front at the dip; the other case is minus this"""
        h,k=q[:2];e=np.hypot(h,k);w=np.arctan2(k,h);E=kepler(2*np.pi*((t-s.tp(e,w))/s.P%1),e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(nu+w)+e*np.cos(w)
    def ra(s,q):
        d=s.d;x,y=s.sky(q,d['t']);a,b=np.sin(d['psi']),np.cos(d['psi']);W=1/np.hypot(d['s'],s.JA);A=np.array([a,b,a*d['t'],b*d['t'],d['f']]).T*W[:,None];z=(d['y']-a*x-b*y)*W;p=np.linalg.lstsq(A,z,rcond=None)[0];s.plx=p[4];return z-A@p
    def fita(s,starts=None,free=False):
        b=None
        for w in np.arange(0,2*np.pi,.8):
            for O in np.arange(0,2*np.pi,.8):
                r=least_squares(s.ra,[.4*np.cos(w),.4*np.sin(w),O,.05,.25],x_scale=[.1,.1,.2,.1,.05],bounds=([-.67,-.67,-20,-1,0],[.67,.67,20,1,2]),max_nfev=60)
                if b is None or r.cost<b.cost:b=r
        s.qa=b.x;s.Ca=np.linalg.inv(b.jac.T@b.jac);s.ca=2*b.cost;return b
    def speeds(s,q,V=None,jit=0):
        """best K for the star-in-front case (negative: companion in front) and its error"""
        V=s.V if V is None else V;W=1/np.hypot(V[:,2],jit);A=np.c_[s.shape(q,yr(V[:,0])),np.ones(len(V))]*W[:,None];C=np.linalg.inv(A.T@A);p=C@(A.T@(V[:,1]*W));return p[0],np.sqrt(C[0,0]),p[1],((V[:,1]*W-A@p)**2).sum(),((V[:,1]*W-W*np.average(V[:,1],weights=W*W))**2).sum()
if __name__=='__main__':
    for n in S:
        s=Star(n)
        for j in np.geomspace(.003,.3,40):
            s.JA=j;
            if j==.003 or True:
                r=s.ra(getattr(s,'qa',[0,0,0,0,0]))
            if not hasattr(s,'qa'):s.JA=.02;s.fita()
            s.JA=j
            if (s.ra(s.qa)**2).sum()<len(s.d['y'])-10:break
        s.fita();q=s.qa;sd=np.sqrt(np.diag(s.Ca));h,k=q[:2]
        print(n,'positions',len(s.d['y']),'noise %.3f'%s.JA,'chi2 %.1f'%s.ca,'e %.3f w(star in front) %.0f'%(np.hypot(h,k),np.degrees(np.arctan2(k,h))%360),'h,k err',sd[:2].round(3),'tilt %.1f+-%.1f a %.3f+-%.3f plx %.3f'%(np.degrees(np.arccos(q[3])),np.degrees(sd[3]),q[4],sd[4],s.plx))
        K=2*np.pi*abs(q[4])/s.plx*4.74047/s.P/np.sqrt(1-h*h-k*k);print('   speed swing expected from the positions if the companion is dark: %.2f'%K)
        for rep in (0,3.):
            K1,e,g,c,c0=s.speeds(q,jit=rep);print('   Gaia speeds n=%d jit %.0f: K %.2f +- %.2f (+ = star in front), mean %.1f, chi2 %.1f, constant %.1f'%(len(s.V),rep,K1,e,g,c,c0))
        rng=np.random.default_rng(1);Q=rng.multivariate_normal(q,s.Ca,400);x=[s.speeds(z)[0] for z in Q if np.hypot(z[0],z[1])<.9];print('   with orbit errors: K %.2f +- %.2f'%(np.mean(x),np.std(x)))
        np.savez('sign%s.npz'%n,q=q,C=s.Ca,JA=s.JA,plx=s.plx)
