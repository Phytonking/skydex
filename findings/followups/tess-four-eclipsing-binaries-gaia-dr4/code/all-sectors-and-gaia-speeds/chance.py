"""TIC 272384235: how special is the match of the one TESS eclipse with Gaia's speeds? The same test with other eclipse times; then the allowed periods and the next eclipses."""
import csv,warnings,numpy as np
from scipy.optimize import least_squares
from rv import load,rv,conj
warnings.filterwarnings('ignore')
t,v,s=load('b').T;TE=3779.2007
def g(p,te):
    q=np.r_[(rv(p,t)-v)/s,max(0,np.hypot(p[2],p[3])-.9)*1e3,max(0,-p[4])*1e3]
    if te is None:return q
    c=conj(p);return np.r_[q,(c-te-p[0]*np.round((c-te)/p[0]))/.01]
free=min((least_squares(g,[31.96,1793+T,.3*np.cos(w),.3*np.sin(w),15,-17],args=(None,),x_scale=[.01,1,.1,.1,1,1],max_nfev=200) for T in np.arange(0,32,4) for w in np.arange(0,6.3,1.05)),key=lambda r:r.cost);P0=free.x;C0=np.linalg.inv(free.jac.T@free.jac)
def one(te):
    c=conj(P0);b=None
    for n in(-1,0,1):  # neighbouring counts of turns
        N=np.round((te-c)/P0[0])+n;P=P0[0]+(te-c-N*P0[0])/N
        for dt in(0,.5,-.5):
            x=P0.copy();x[0]=P;x[1]=P0[1]+dt;r=least_squares(g,x,args=(te,),x_scale=[.01,1,.1,.1,1,1],max_nfev=200)
            if b is None or r.cost<b.cost:b=r
    return 2*b.cost,b
if __name__=='__main__':
    m0=2*free.cost;m,b=one(TE);print('speeds alone: misfit %.1f, P %.4f; with the eclipse: %.1f, P %.4f +- %.4f, K %.1f, e %.2f, w %.0f'%(m0,P0[0],m,b.x[0],np.linalg.inv(b.jac.T@b.jac)[0,0]**.5,b.x[4],np.hypot(*b.x[2:4]),np.degrees(np.arctan2(b.x[3],b.x[2]))))
    G=np.arange(0,32,.5);M=np.array([one(TE+a)[0] for a in G]);print('same test with the eclipse moved through one turn: misfit as low in %d of %d places'%((M<=m+1e-6).sum(),len(G)));print('  ',' '.join('%.1f:%.1f'%(a,z-m0) for a,z in zip(G,M)))
    np.save('b_best.npy',b.x)
    # allowed periods: Gaia brightness must not show the star at full light inside an eclipse
    R=[r for r in csv.DictReader(open('d/b.EPOCH_PHOTOMETRY')) if r['g_flux']];tp=np.array([float(r['g_obs_time'])-1802.5 for r in R]);f=np.array([float(r['g_flux']) for r in R]);f/=np.median(f)
    ok=[]
    for P in np.arange(31.85,32.02,.0005):
        d=(tp-TE+P/2)%P-P/2;k=abs(d)<.18
        x=b.x.copy();x[0]=P;r=least_squares(lambda y:g(np.r_[P,y],TE),x[1:],x_scale=[1,.1,.1,1,1],max_nfev=200);ok.append((P,2*r.cost-m,k.sum(),f[k].max() if k.any() else 0))
    ok=np.array(ok);q=ok[:,1]<4;print('periods within 2 sigma of the speeds: %.3f to %.3f'%(ok[q,0].min(),ok[q,0].max()),'| of these ruled out by a Gaia pass at full light:',(ok[q,2]>0).sum(),'of',q.sum())
    a=ok[q&(ok[:,2]==0),0];c=np.split(a,np.flatnonzero(np.diff(a)>.0008)+1);print('left:',' '.join('%.4f-%.4f'%(z[0],z[-1]) for z in c))
