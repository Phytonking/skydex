"""The other meeting (red dwarf in front): does it miss, and does Kepler see anything? Also the next dips."""
import numpy as np,lc,datetime
from astropy.time import Time
rng=np.random.default_rng(0)
for n,b,eb,after,w in(('2677',.811,.02,59.92,1.5),('5833',.814,.03,298.0,16)):
    z=np.load('joint%s.npz'%n);r=z['ro']/z['rd'];k={'2677':.20,'5833':.146}[n];x=rng.normal(b,eb,len(r))*r;print(n,'closest pass at the other meeting: %.2f (%.2f-%.2f) star radii; touches if below %.2f: %.0f%%'%(*np.percentile(x,[50,16,84]),1+k,100*(x<1+k).mean()))
    K,P,t0,T=lc.S[n];D=lc.load(K);ph=(D[:,0]-t0-after+P/2)%P-P/2;cyc=np.round((D[:,0]-t0-after)/P).astype(int);low=[];seen=0
    for c in np.unique(cyc[abs(ph)<w]):
        for o in np.arange(-w,w+.01,.125):
            tc=t0+after+c*P+o;r_=lc.flat(D,tc,6)
            if r_ is None:continue
            m=abs(r_[0])<3
            if m.sum()>=6:low.append((1e6*r_[1][m].mean(),c,o));seen+=1
    low.sort();print('   windows of 6 h looked at',seen,'cycles',sorted(set(int(l[1]) for l in low)),'deepest',[(round(float(a)),int(c),round(float(o),2)) for a,c,o in low[:3]])
    sp={'2677':.0008527,'5833':.005765}[n]
    for c in range(10,40):
        t=t0+2454833+c*P;J=Time(t,format='jd',scale='tdb')
        if 2026.99<J.decimalyear<2029.3:print('   dip %d: %s UTC (barycentre) +- %.1f h'%(c,J.utc.iso[:16],24*np.hypot(.004,(c-3)*sp)))
