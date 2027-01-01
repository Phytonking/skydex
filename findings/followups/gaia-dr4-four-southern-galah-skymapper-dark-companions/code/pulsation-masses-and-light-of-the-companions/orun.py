"""Joint Gaia orbit (own fit, jf.py) of each star for a list of giant masses; cost of lighter companions."""
import sys,numpy as np,jf
from multiprocessing import Pool
# key: id, M1 first guess, err, P(yr)
jf.S={'A':('4677064873898524800',1.34,.1,2.323),'B':('5478052665165275776',1.32,.1,1.361),'C':('5286476512216959232',1.42,.1,3.334),'D':('6362128458495488512',.98,.1,3.318),'E':('5468674518174169984',1.4,.1,3.08)}
def one(k):
    d=jf.load(k);M1=jf.S[k][1];c,q=jf.fit(d,M1,jf.grid(k,np.random.default_rng(1))[::2],nf=40);q=jf.noise(d,q,M1);b=jf.fit(d,M1,[q]);q=b[1];r1,r2,p,g,K=jf.solve(q,d,M1);P=np.exp(q[0])
    o=f"{k} {jf.S[k][0]} passes {len(r1)} speeds {len(r2)} extra noise {d['ja']:.3f} mas {d['jv']:.2f} km/s zp {d['zp']:.3f} | P {P*365.25:.1f} d e {q[1]:.3f} incl {np.degrees(np.arccos(q[5])):.1f} K {K:.2f} plx {p[4]:.4f}\n"
    # error of M2 at fixed M1 from curvature + table
    f=[]
    for M in(.8,1.,1.1,1.2,1.3,1.4,1.5,1.6,1.8,2.0):
        x=jf.fit(d,M,[q]);m2=x[1][6];y=jf.fit(d,M,[x[1]],M2=m2*1.03);s=m2*.03/np.sqrt(max(y[0]-x[0],1e-9));f.append(f"{k},{M},{m2:.3f},{s:.3f},{x[0]:.1f}")
    return o,f
if __name__=='__main__':
    h=open('orbm.csv','w');h.write('star,giant_msun,companion_msun,err_at_fixed_giant,chi2\n')
    with Pool(5) as p:
        for o,f in p.imap(one,list(jf.S)):print(o,'  '.join(','.join(x.split(',')[1:]) for x in f),flush=True);h.write('\n'.join(f)+'\n')
