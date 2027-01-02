"""TIC 229071119: orbit of both stars from Gaia DR4's single-visit speeds, once with Gaia's star labels and once without them (each visit may be swapped)."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
PE=21.528937;T0=1369.32066
def load():
    o=[]
    for r in csv.DictReader(open('d/tic.EPOCH_PARAMETERS_RVS_DOUBLE')):
        o.append([float(r['obs_time_rv'])-1802.5]+[float(r[k]) for k in('radial_velocity_primary','radial_velocity_primary_error','radial_velocity_secondary','radial_velocity_secondary_error')]+[r['is_reordered'].lower()=='true'])
    o=np.array(o,float);return o[np.argsort(o[:,0])]
def singles():
    return np.array([[float(r['obs_time_rv'])-1802.5,float(r['radial_velocity']),float(r['radial_velocity_error'])] for r in csv.DictReader(open('d/tic.EPOCH_PARAMETERS_RVS_SINGLE'))])
def nu(t,P,Tp,e):
    M=(2*np.pi*(t-Tp)/P+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(25):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
# parameters: P, Tp, e cos w, e sin w, K1, K2, mean speed
def model(x,t):
    e=min(np.hypot(x[2],x[3]),.95);w=np.arctan2(x[3],x[2]);c=np.cos(nu(t,x[0],x[1],e)+w)+e*np.cos(w);return x[6]+x[4]*c,x[6]-x[5]*c
def res(x,D,free,jit,each=False):
    a,b=model(x,D[:,0]);s1=np.hypot(D[:,2],jit);s2=np.hypot(D[:,4],jit);A=np.c_[(D[:,1]-a)/s1,(D[:,3]-b)/s2]
    if free:
        B=np.c_[(D[:,1]-b)/s1,(D[:,3]-a)/s2];k=(B**2).sum(1)<(A**2).sum(1);A=np.where(k[:,None],B,A)
        if each:return A,k
    return (A,np.zeros(len(D),bool)) if each else A.T.ravel()
def job(a):
    D,free,jit,P,Pf,seed,loss=a;g=np.random.default_rng(seed);b=None
    for _ in range(40):
        e=g.uniform(0,.8);w=g.uniform(0,2*np.pi);x0=[P,g.uniform(1000,1000+P),e*np.cos(w),e*np.sin(w),g.uniform(35,75),g.uniform(35,75),-1]
        lo=[P-(.02 if Pf else 1e-7),0,-.95,-.95,5,5,-20];hi=[P+(.02 if Pf else 1e-7),3000,.95,.95,150,150,20]
        try:r=least_squares(res,x0,args=(D,free,jit),bounds=(lo,hi),loss=loss,x_scale=[.001,.1,.01,.01,1,1,1],max_nfev=120)
        except ValueError:continue
        if b is None or r.cost<b.cost:b=r
    return b.cost,b.x,b.jac
def best(D,free,jit=.5,P=PE,Pf=True,loss='soft_l1',p=None,n=8):
    R=(p.map if p else map)(job,[(D,free,jit,P,Pf,s,loss) for s in range(n)]);return min(R,key=lambda r:r[0])
def norm(x):
    """the star eclipsed at T0 is called B: give the time and side of both line-ups"""
    e=np.hypot(x[2],x[3]);w=np.arctan2(x[3],x[2]);o=[]
    for tar in(np.pi/2-w,-np.pi/2-w):
        E=2*np.arctan2(np.sqrt(1-e)*np.sin(tar/2),np.sqrt(1+e)*np.cos(tar/2));tc=x[1]+(E-e*np.sin(E))/2/np.pi*x[0];o.append((((tc-T0)/PE+.5)%1-.5,(1-e*e)/(1+e*np.cos(tar))))
    return e,np.degrees(w)%360,o
def mass(x):
    e=np.hypot(x[2],x[3]);M=1.036149e-7*x[0]*(x[4]+x[5])**2*(1-e*e)**1.5;return M*x[5],M*x[4]
def say(nm,c,x,J,D,free,jit):
    A,k=res(x,D,free,jit,True);v=A*np.c_[np.hypot(D[:,2],jit),np.hypot(D[:,4],jit)];e,w,o=norm(x);C=np.linalg.pinv(J.T@J).diagonal()**.5
    print(f'{nm}: cost {c:.1f} chi2 {(A**2).sum():.1f} for {2*len(D)-7} | P {x[0]:.4f} e {e:.4f} w {w:.1f} K {x[4]:.2f} {x[5]:.2f} (+-{C[4]:.2f} {C[5]:.2f}) mean {x[6]:.2f} | masses x sin3i {mass(x)[0]:.3f} {mass(x)[1]:.3f} | line-ups at eclipse phase {o[0][0]:+.4f} ({o[0][1]:.2f} a) {o[1][0]:+.4f} ({o[1][1]:.2f} a) | scatter {v.std():.2f}, worst {abs(v).max():.1f} km/s, visits >5 errors off {(abs(A)>5).any(1).sum()}, swapped {k.sum()}');return A,k,v
if __name__=='__main__':
    D=load();S=singles();print('visits with two speeds',len(D),'with one',len(S),'Gaia reordered flag true in',int(D[:,5].sum()))
    with Pool(8) as p:
        for nm,free in(('Gaia labels',False),('labels free',True)):
            for Pf in(True,):
                c,x,J=best(D,free,p=p);A,k,v=say(nm,c,x,J,D,free,.5)
        np.save('x.npy',x);np.save('swap.npy',k)
        print('swapped against the reordered flag:',[(int(a),int(b)) for a,b in zip(k,D[:,5])])
        for d,a,b,s in zip(D,v[:,0],v[:,1],k):print('%.3f turn %+.3f  %.1f %.1f  %s left over %+.1f %+.1f'%(d[0],((d[0]-T0)/PE+.5)%1-.5,d[1],d[3],'SWAP' if s else '    ',a,b))
        m=model(x,S[:,0]);print('visits with one speed: turn, single speed, expected speeds');[print('%.3f %+.3f  %.1f +- %.1f  expected %.1f %.1f'%(s[0],((s[0]-T0)/PE+.5)%1-.5,s[1],s[2],a,b)) for s,a,b in zip(S,*m)]
        # other periods, labels free: is 21.53 d needed?
        print('labels free, other periods:');Q=[3.1061,PE/2,PE*2/3,PE*2,PE*1.5,20.3,22.9]
        R=p.map(job,[(D,True,.5,P,True,s,'soft_l1') for P in Q for s in range(3)])
        for i,P in enumerate(Q):r=min(R[3*i:3*i+3],key=lambda r:r[0]);print('  P %.4f cost %.1f e %.2f K %.1f %.1f'%(r[1][0],r[0],np.hypot(r[1][2],r[1][3]),r[1][4],r[1][5]))
