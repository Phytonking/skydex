"""Clock offset in ZTF (g, r) per season and in each Gaia eclipse point, free of any third-star model; TESS as the check where both exist"""
import pickle,csv,numpy as np
from times import ecl
Q,R,G,T0,P=pickle.load(open('d/times.pkl','rb')); TT=np.array([(r[2],r[3],r[4],r[1]%2) for r in R]); G=[g for g in G if g[0]!='ZTF i']; yr=lambda t:2014.9377+t/365.25
def model(g,oc,d): n,t,f,s,k,x=g; return 1-np.where(k%2==0,d[0]*ecl(x-oc,*Q[0]),d[1]*ecl(x-oc,*Q[1]))
def chi(g,oc,d,sel): r=(g[2]-model(g,oc,d))/np.hypot(g[3],SJ[g[0]]*(abs(g[5])<.07)); return (np.minimum(r[sel]**2,16)).sum()
SJ={'ZTF g':0.,'ZTF r':0.,'Gaia G':0.}; H=np.arange(-25,25.01,.1)/1440
def depths(g,oc): # depths with the clock known
    k,x=g[4],g[5]; o=[]
    for q in(0,1): w=(k%2==q)&(abs(x)<.13); s=ecl(x[w]-oc(g[1][w]),*Q[q]); y=1-g[2][w]; u=np.ones(w.sum(),bool); 
    return o
if __name__=='__main__':
    from scipy.optimize import minimize
    w=csv.writer(open('seasons.csv','w'),lineterminator='\n'); w.writerow('light,year,btjd,oc_min,err_min,points_in_eclipse,tess_oc_min'.split(','))
    ed=np.arange(2017.9,2026,.5)
    for g in G[:2]:
        # depths shared by all seasons; offset free per half year
        b=np.digitize(yr(g[1]),ed)
        def prof(d): return sum(min(chi(g,o,d,b==i) for o in H[::5]) for i in np.unique(b))
        o=minimize(prof,[.34,.1],method='Nelder-Mead',options=dict(xatol=.002,fatol=.5)); d=o.x; i0=(abs(g[5])<.07); print(g[0],'depths %.3f %.3f'%tuple(d),'chi2 %.0f for %d points'%(o.fun,len(g[1])))
        for i in np.unique(b):
            m=b==i; c=np.array([chi(g,o_,d,m) for o_ in H]); j=c.argmin(); z=np.exp(-.5*(c-c[j])); z/=z.sum(); mu=(H*z).sum()*1440; sg=np.sqrt(((H*1440-mu)**2*z).sum()); ins=(m&i0); tm=g[1][ins].mean() if ins.any() else np.nan; near=abs(TT[:,0]-tm)<75 if ins.any() else np.zeros(len(TT),bool)
            if ins.sum()<4: continue
            T='%.2f'%np.average(TT[near,1]) if near.sum()>3 else ''; print('  %.2f: O-C %6.2f +- %.2f min, %2d points in eclipse, TESS %s'%(yr(tm),mu,sg,ins.sum(),T)); w.writerow([g[0],'%.3f'%yr(tm),'%.1f'%tm,'%.2f'%mu,'%.2f'%sg,ins.sum(),T])
    for s in sorted({r[0] for r in R},key=lambda s:int(s[6:])): z=np.array([(r[2],r[3],r[4],r[1]%2) for r in R if r[0]==s]); print(s,'%.2f'%yr(z[:,0].mean()),'O-C primary %.2f, secondary %.2f, scatter %.2f'%(z[z[:,3]==0,1].mean(),z[z[:,3]==1,1].mean(),z[:,1].std()))
    g=G[2]
    for t,f,k,x in zip(g[1],g[2],g[4],g[5]):
        if abs(x)<.09: print('Gaia %.3f'%yr(t),'primary' if k%2==0 else 'secondary','%.1f min from the clock, light %.4f'%(x*1440,f))
