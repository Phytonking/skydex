"""Gaia's position readings against each orbit: only the size and the direction of the light path are free."""
import numpy as np,shutil
from ap import load,base,fit
from duo import mk
for k,ob in(('cep','cep'),('aql','aql')):
    shutil.copy(f'd/{k}.EPOCH_ASTROMETRY',f'd/EPOCH_ASTROMETRY_{k}.csv');s=mk(k);b=np.genfromtxt(f'c_{k}.csv',delimiter=',');b=b[b[:,1]==1][0][2:];D=load(k);t=(D[:,0]+7.5)*365.25-1802.5;X0=base(D)
    def go(sh,full=False):
        a,r,e,w=s.orb(b,t+sh);x=r*np.cos(a);y=r*np.sin(a)*b[8];X=np.column_stack([X0,np.sin(D[:,1])*x,np.cos(D[:,1])*x]);return fit(X,D[:,3],D[:,4],.01)
    p,C,r,n=go(0);_,_,r0,n0=fit(X0,D[:,3],D[:,4],.01);f=lambda r:np.minimum((r/np.hypot(D[:,4],n))**2,25).sum();a0=np.hypot(p[5],p[6]);u=p[5:7]/a0;ea=(u@C[5:,5:]@u)**.5
    z=np.array([f(go(x)[2]) for x in np.linspace(.08*b[0],.92*b[0],60)]);print(k,'passes %d, extra scatter %.3f (%.3f without), misfit %.1f against %.1f; parallax %.3f +- %.3f; light path %.3f +- %.3f mas; 60 wrong dates: %.1f to %.1f, as good as the real one plus 4: %d at shifts %s d'%(len(D),n,n0,f(r),f(r0),p[2],C[2,2]**.5,a0,ea,z.min(),z.max(),(z<f(r)+4).sum(),[round(float(v)) for v in np.linspace(.08*b[0],.92*b[0],60)[z<f(r)+4]]))
    e=np.hypot(b[2],b[3]);print('   giant path %.3f AU (times 1/sin i), light path %.3f AU at parallax+.04'%(b[4]*b[0]*86400*np.sqrt(1-e*e)/2/np.pi/1.495978707e8,a0/(p[2]+.04)))
