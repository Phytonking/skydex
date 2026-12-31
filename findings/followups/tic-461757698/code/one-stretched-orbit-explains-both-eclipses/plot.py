import numpy as np,phot as F
p=np.load('d/phot.npy')[0,1:]; B=13.8668; pts={'short':[], 'long':[]}
for i,d in enumerate(F.D[:5]):
    n='long' if d[0] in ('T12','T103') else 'short'; c=p[0]+(B if n=='long' else 0); x=((d[1]-c+p[1]/2)%p[1]-p[1]/2)*24; pts[n]+=[(a,b/(p[7]*p[11+i])*100) for a,b in zip(x,d[2]) if abs(a)<16]
w=lambda n,a:np.savetxt(n,np.array(sorted(a)),delimiter=',',header='x,y',comments='',fmt='%.2f')
w('p_short.csv',[a for a in pts['short'] if abs(a[0])<8]); w('p_long.csv',pts['long']); x=np.linspace(-14,14,57)
w('p_ms.csv',[(a,-100*b) for a,b in zip(x,F.lost(p,p[0]+x/24,p[8]))if abs(a)<8]); w('p_ml.csv',[(a,-100*b) for a,b in zip(x,F.lost(p,p[0]+B+x/24,p[8]))])
