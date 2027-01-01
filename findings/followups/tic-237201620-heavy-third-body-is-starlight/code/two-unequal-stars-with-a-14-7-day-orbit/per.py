"""Period search in Gaia's own single speeds of TIC 237201620: sine (and sine + the 4.7-year motion), shuffled dates as control."""
import csv,numpy as np
from sp import kep
from multiprocessing import Pool
R=[r for r in csv.DictReader(open('d/rvs1.csv')) if r['rv_validity_flag']=='true']
t=np.array([float(r['obs_time_rv'])-1802.5 for r in R]);v=np.array([float(r['radial_velocity']) for r in R]);e=np.array([float(r['radial_velocity_error']) for r in R])
W=kep(t,1729.,.246,np.radians(119.3),2459444.-2457000,1.)
def scan(a):
    f0,f1,y,e,wide,tt=a;f=np.arange(f0,f1,.06/np.ptp(t));w=1/e**2
    B=[np.ones_like(tt)]+([W] if wide else []);Q=np.linalg.qr(np.array(B).T/e[:,None])[0];q=y/e-Q@(Q.T@(y/e))
    c=np.cos(2*np.pi*f[:,None]*tt)/e;s=np.sin(2*np.pi*f[:,None]*tt)/e;c-=c@Q@Q.T;s-=s@Q@Q.T
    cc,ss,cs=(c*c).sum(1),(s*s).sum(1),(c*s).sum(1);yc,ys=c@q,s@q;D=cc*ss-cs**2;g=(yc**2*ss-2*yc*ys*cs+ys**2*cc)/D
    A=np.hypot((yc*ss-ys*cs)/D,(ys*cc-yc*cs)/D);return f,g,A,(q@q)
if __name__=='__main__':
    print(len(t),'chi2 constant',(((v-np.average(v,weights=1/e**2))/e)**2).sum());E=np.linspace(1/1000,4.,10)
    with Pool(9) as p:
        for wide in(0,1):
            o=p.map(scan,[(a,b,v,e,wide,t) for a,b in zip(E[:-1],E[1:])]);f,g,A=[np.concatenate([x[i] for x in o]) for i in range(3)];c0=o[0][3];k=np.argsort(-g);L=[]
            for i in k:
                if all(abs(f[i]-x[0])>.0015 for x in L):L.append((f[i],g[i],A[i]))
                if len(L)==10:break
            print('wide' if wide else 'plain','chi2 start %.0f'%c0);print('\n'.join('P %.6f d f %.5f chi2 %.1f K %.1f'%(1/x[0],x[0],c0-x[1],x[2]) for x in L))
        rng=np.random.default_rng(1);z=[]
        for s in range(18):
            i=rng.permutation(len(v));o=p.map(scan,[(a,b,v[i],e[i],0,t) for a,b in zip(E[:-1],E[1:])]);z.append(o[0][3]-max(x[1].max() for x in o))
        print('shuffled best chi2',np.round(sorted(z)))
