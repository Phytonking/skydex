"""Orbit from our 16 speeds alone: period search without TESS, predicted dips; then with the TESS period; listed period; Gaia speeds as a check; mass"""
import csv,numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
R=list(csv.DictReader(open('sp.csv'))); c=lambda k:np.array([float(r[k]) for r in R]); t,v,e=c('t'),c('v'),c('e')
def kep(M,ec):
    M=(M+np.pi)%(2*np.pi)-np.pi; A=M+ec*np.sign(M)*.85
    for _ in range(40): A=A-(A-ec*np.sin(A)-M)/(1-ec*np.cos(A))
    return 2*np.arctan2(np.sqrt(1+ec)*np.sin(A/2),np.sqrt(1-ec)*np.cos(A/2))
def mod(p,t): P,Tp,h,k,K,g=p; ec=h*h+k*k; w=np.arctan2(k,h); f=kep(2*np.pi*(t-Tp)/P,ec); return g+K*(np.cos(f+w)+ec*np.cos(w))
def fit(P0,v=v,e=e,fixP=False,js=.0):
    s=np.sqrt(e*e+js*js); best=None
    for tp in np.arange(3747,3750.1,1.):
        for w in (90,135,180,225,270):
            x0=[P0,tp,.7*np.cos(np.radians(w)),.7*np.sin(np.radians(w)),5.,-1.]
            f=(lambda q:(mod([P0,*q],t)-v)/s) if fixP else (lambda q:(mod(q,t)-v)/s)
            try: a=least_squares(f,x0[1:] if fixP else x0,x_scale=([] if fixP else [.1])+[.1,.1,.1,1,1],max_nfev=200)
            except Exception: continue
            if best is None or a.cost<best[0]: best=(a.cost,np.r_[P0,a.x] if fixP else a.x,a)
    return best
def conj(p):
    """time of the dip: star's companion in front"""
    P,Tp,h,k,K,g=p; ec=h*h+k*k; w=np.arctan2(k,h); nu=np.pi/2-w; E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(nu/2)); return Tp+P*(E-ec*np.sin(E))/2/np.pi
def mass(K,P,ec,M=1.2,inc=90.):
    f=1.036149e-7*K**3*P*(1-ec*ec)**1.5; m=.08
    for _ in range(80): m=(f*(M+m)**2)**(1/3)/np.sin(np.radians(inc))
    return m
def one(P): a=fit(P,fixP=True,js=.01); return P,2*a[0]
if __name__=='__main__':
    G=np.r_[np.arange(10,40,.25)]
    with Pool(9) as p: S=p.map(one,G)
    S=np.array(S); i=np.argsort(S[:,1])[:4]; print('fixed-period search 10-40 d, best:',[(float(a),round(float(b),1)) for a,b in S[i]],'| at the listed 22.31 d: chi2 %.0f'%(2*fit(22.3095,fixP=True,js=.01)[0]))
    a=fit(27.25,js=.01); p=a[1]; C=np.linalg.inv(a[2].jac.T@a[2].jac); print('speeds alone: P %.3f +- %.3f d, chi2 %.1f for 10 (with 10 m/s added)'%(p[0],C[0,0]**.5,2*a[0]),'left over %.1f m/s'%(1e3*np.std((mod(p,t)-v)[c('snr')>8])))
    D=np.random.default_rng(1).multivariate_normal(p,C,4000); tr=np.array([conj(x) for x in D])
    for n,obs in ((-78,1618.53),(-51,2354.76),(-24,3091.01),(14,4127.22),(15,4154.49)): d=tr+n*D[:,0]; print('   dip %d predicted %.2f +- %.2f; reference %.2f'%(n,d.mean(),d.std(),obs))
    Pt=27.26823
    for lab,vv,ee in (('all',v,e),('blue',c('blue'),c('eb')),('middle',c('mid'),c('em')),('red',c('red'),c('er'))):
        a=fit(Pt,vv,ee,True,.005); q=a[1]; C=np.linalg.inv(a[2].jac.T@a[2].jac); ec=q[2]**2+q[3]**2; D=np.random.default_rng(2).multivariate_normal(q[1:],C,5000); E=D[:,1]**2+D[:,2]**2; w=np.degrees(np.arctan2(q[3],q[2]))%360; ds=(1+E*np.sin(np.arctan2(D[:,2],D[:,1])))**3/(1-E*E)**1.5; tc=np.array([conj([Pt,*x]) for x in D[:800]]); print('%-7s P fixed: K %.3f +- %.3f km/s, stretch %.4f +- %.4f, angle %.1f, chi2 %.1f for 11, left over %.1f m/s, dip at %.3f +- %.3f, density factor %.3f +- %.3f, mass for 1.10/1.20/1.30 Suns: %.1f %.1f %.1f Jupiters'%(lab,q[4],C[3,3]**.5,ec,E.std(),w,2*a[0],1e3*np.std((mod(q,t)-vv)[c('snr')>8]),tc.mean()+15*Pt,tc.std(),ds.mean(),ds.std(),*[1047.57*mass(q[4],Pt,ec,M) for M in (1.1,1.2,1.3)]))
        if lab=='all': Q=q; np.save('d/orb.npy',np.r_[q,ec,ds.mean(),ds.std()])
    g=[r for r in csv.DictReader(open('d/rvs.csv')) if r['rv_validity_flag']=='true']; gt=np.array([float(r['obs_time_rv'])-1802.5 for r in g]); gv=np.array([float(r['radial_velocity']) for r in g]); ge=np.array([float(r['radial_velocity_error']) for r in g]); m=mod(Q,gt)-Q[5]; W=1/ge**2; f=lambda m:(((gv-m-np.average(gv-m,weights=W))/ge)**2).sum(); sh=[f(mod([Pt,Q[1]+d,*Q[2:]],gt)-Q[5]) for d in np.random.default_rng(3).uniform(2,25,500)]; A=np.c_[m,np.ones(len(m))]/ge[:,None]; z=np.linalg.lstsq(A,gv/ge,rcond=None)[0]; C=np.linalg.inv(A.T@A)
    print('Gaia: %d speeds, chi2 with our orbit %.1f, steady star %.1f, orbit moved to 500 wrong times: lowest %.1f | swing seen by Gaia / ours %.2f +- %.2f'%(len(g),f(m),f(0*m),min(sh),z[0],C[0,0]**.5))
