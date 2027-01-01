"""Mass and radius; predicted star density; next dip; plot data"""
import csv,numpy as np,orb
K,e,w=np.load('d/orb.npy'); r=np.random.default_rng(7); N=len(K)
for M,eM,R,eR,n in ((1.30,.10,1.79,.07,'our star'),(1.20,.14,1.90,.09,'star of the entry'),(1.36,.06,1.82,.04,'Gaia DR3 star')): m=orb.mass(K,e,M,eM); rp=r.normal(.0510,.0010,N)*r.normal(R,eR,N)/.10276; print('%s (%.2f +- %.2f heavy, %.2f +- %.2f wide): mass %s, radius %s Jupiters; density for the dips %.3f'%(n,M,eM,R,eR,orb.q(m,'%.1f'),orb.q(rp,'%.2f'),M/R**3*1.271))
T=2997.4613+40*35.788466; e_=np.hypot(.0012,40*5.7e-5)*1440; print('next dip BJD 2457000 + %.4f +- %.1f min; TOI list later by %.0f min, error %.0f'%(T,e_,(2997.460352+40*35.7890963-T)*1440,np.hypot(.0035,40*.0011875)*1440))
s=orb.F('v','e'); g=orb.g; ec,an=.282,8.; q=orb.base(s['t'],ec,an); W=1/(s['e']**2+.048**2); X=np.c_[q,np.ones(12)]; z=np.linalg.solve((X*W[:,None]).T@X,(X*W[:,None]).T@s['v']); print('left over %.0f m/s rms'%(1000*np.std(s['v']-X@z)))
E_=orb.E; X=np.c_[q,np.ones(12)]; ze=np.linalg.lstsq(X,E_['v'],rcond=None)[0]; P,T0=orb.P,orb.T0
for n,d,off in (('p_our',s,z[1]),('p_entry',E_,ze[1])):
    o=csv.writer(open(n+'.csv','w'),lineterminator='\n'); o.writerow(['place','speed']); [o.writerow(['%.4f'%a,'%.3f'%b]) for a,b in sorted(zip(((d['t']-T0)/P+.5)%1-.5,d['v']-off))]
x=np.linspace(-.5,.5,121); o=csv.writer(open('p_orbit.csv','w'),lineterminator='\n'); o.writerow(['place','speed']); [o.writerow(['%.4f'%a,'%.3f'%b]) for a,b in zip(x,z[0]*orb.base(T0+x*P,ec,an))]
