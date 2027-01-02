"""BD+42 3880: orbit of both stars from Gaia DR4's single-visit speeds, without any use of the eclipses; then where the stars line up, against the eclipse clock of the finding."""
import csv,numpy as np
from scipy.optimize import least_squares,brentq
T0,P0,PH2=3237.26931,14.350940,.75797
def load():
    o=[]
    for r in csv.DictReader(open('d/bd/double.csv')):
        try:o.append([float(r['obs_time_rv'])-1802.5]+[float(r[k]) for k in('radial_velocity_primary','radial_velocity_primary_error','radial_velocity_secondary','radial_velocity_secondary_error')])
        except ValueError:pass
    return np.array(sorted(o))
def nu(t,P,Tp,e):
    M=(2*np.pi*(t-Tp)/P+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
def model(x,t):P,Tp,h,k,K1,K2,g=x[:7];e=np.hypot(h,k);w=np.arctan2(k,h);c=np.cos(nu(t,P,Tp,e)+w)+e*np.cos(w);return g+K1*c,g-K2*c
def res(x,D,jit=1.,d=0):
    a,b=model(x,D[:,0]);
    if len(x)>7:a=a+x[7];
    return np.r_[(D[:,1]-a)/np.hypot(D[:,2],jit),(D[:,3]-b)/np.hypot(D[:,4],jit)]
def fit(D,jit=1.,P=P0,free=8):
    b=None
    for Tp in np.arange(0,P0,1.2):
        for w in np.arange(0,6.28,1.05):
            x=np.r_[P,2500+Tp,.45*np.cos(w),.45*np.sin(w),85,80,0,0.][:free]
            try:r=least_squares(res,x,args=(D,jit),x_scale=np.array([.001,.2,.1,.1,5,5,5,2])[:free],loss='soft_l1',max_nfev=200,bounds=([14.2,2400,-.9,-.9,1,1,-200,-40][:free],[14.5,2600,.9,.9,300,300,200,40][:free]))
            except ValueError:continue
            if b is None or r.cost<b.cost:b=r
    return b
def conj(x):
    """times when star 1 is exactly behind (1) or in front (2), nearest to the middle eclipse"""
    P,Tp,h,k=x[:4];e=np.hypot(h,k);w=np.arctan2(k,h);o=[]
    for target in(np.pi/2,-np.pi/2):       # nu+w = 90: star 1 far side? (its speed passes the mean going towards us)
        v=target-w;E=2*np.arctan2(np.sqrt(1-e)*np.sin(v/2),np.sqrt(1+e)*np.cos(v/2));M=E-e*np.sin(E);o.append(Tp+M/2/np.pi*P)
    return o
if __name__=='__main__':
    D=load();print('visits with both stars',len(D),'median error %.2f %.2f'%(np.median(D[:,2]),np.median(D[:,4])))
    for jit in(.5,1.,2.):
        b=fit(D,jit);x=b.x;r=res(x,D,jit)*np.r_[np.hypot(D[:,2],jit),np.hypot(D[:,4],jit)];n=len(D);e=np.hypot(x[2],x[3]);print('added scatter %.1f: P %.5f Tp %.3f e %.4f w1 %.2f K1 %.2f K2 %.2f mean %.2f offset of star 1 %.2f | rms %.2f %.2f km/s, worst %.1f'%(jit,x[0],x[1],e,np.degrees(np.arctan2(x[3],x[2]))%360,*x[4:8],1.48*np.median(abs(r[:n])),1.48*np.median(abs(r[n:])),abs(r).max()))
    C=np.linalg.inv(b.jac.T@b.jac);print('errors',np.round(C.diagonal()**.5,5))
    i=np.argsort(D[:,0]);ph=((D[:,0]-T0)/P0)%1
    for j in range(n):print('%.2f phase %.3f  v1 %.1f (%.1f) v2 %.1f (%.1f) left %+.1f %+.1f'%(D[j,0],ph[j],D[j,1],D[j,2],D[j,3],D[j,4],r[j],r[n+j]))
    for nm,t in zip(('star 1 behind','star 1 in front'),conj(x)):print(nm,'at eclipse phase %.4f'%(((t-T0)/P0)%1),'(with the speeds\' own period carried to TESS: %.4f)'%(((t-T0)/P0+ (T0-t)/P0*(1-P0/x[0]))%1))
    M=1.036149e-7*x[0]*(x[4]+x[5])**2*(1-e*e)**1.5;print('masses x sin^3 i: %.3f %.3f'%(M*x[5],M*x[4]))
