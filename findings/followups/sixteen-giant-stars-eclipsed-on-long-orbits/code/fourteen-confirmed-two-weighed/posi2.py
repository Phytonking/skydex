"""Gaia positions: size of the light path measured with the orbit shape fixed, against the size the masses and the light shares ask for."""
import numpy as np,shutil
from ap import load,base,fit
from two import mk
for k in('s01','s03'):
    shutil.copy(f'd/{k}.EPOCH_ASTROMETRY',f'd/EPOCH_ASTROMETRY_{k}.csv');s=mk(k);X_=np.genfromtxt(f'd/post_{k}.csv',delimiter=',');b=np.median(X_,0);D=load(k);t=(D[:,0]+7.5)*365.25-1802.5;X0=base(D)
    def go(sh,ci=b[8]):
        a,r,e,w=s.orb(b,t+sh);x=r*np.cos(a);y=r*np.sin(a)*ci;X=np.column_stack([X0,np.sin(D[:,1])*x,np.cos(D[:,1])*x,np.cos(D[:,1])*y,-np.sin(D[:,1])*y]);return X
    def full(sh):
        # direction th and size free; both turning senses
        from scipy.optimize import least_squares
        a,r,e,w=s.orb(b,t+sh);best=None
        for sg in(1,-1):
            x=r*np.cos(a);y=sg*r*np.sin(a)*b[8]
            for th in np.radians(np.arange(0,360,3)):
                u=np.sin(D[:,1]-0)*(x*np.sin(th)+y*np.cos(th))+np.cos(D[:,1])*(x*np.cos(th)-y*np.sin(th));p,C,r_,n=fit(np.column_stack([X0,u]),D[:,3],D[:,4],.01);c=np.minimum((r_/np.hypot(D[:,4],.06))**2,25).sum()
                if p[5]>0 and(best is None or c<best[0]):best=(c,p[5],C[5,5]**.5,np.degrees(th),sg,p[2],C[2,2]**.5,n)
        return best
    _,_,r0,n0=fit(X0,D[:,3],D[:,4],.01);c0=np.minimum((r0/np.hypot(D[:,4],.06))**2,25).sum();B=full(0);print(k,'passes',len(D),'misfit without orbit %.0f with %.0f; light path %.3f +- %.3f mas, parallax %.3f +- %.3f, extra scatter %.3f'%(c0,B[0],B[1],B[2],B[5],B[6],B[7]))
    l=X_[:,s.names.index('l2_GG')];M1,M2,a=X_[:,-3],X_[:,-2],X_[:,-1]/215.03;need=a*(M2/(M1+M2)-l)*(B[5]+.03);print('   asked for by masses and light shares: %.3f +- %.3f mas (sizes in suns and parallax + 0.03)'%(need.mean(),need.std()))
    z=[full(x)[0] for x in np.linspace(.1,.9,17)*b[0]];print('   17 wrong dates: misfit %.0f to %.0f'%(min(z),max(z)))
