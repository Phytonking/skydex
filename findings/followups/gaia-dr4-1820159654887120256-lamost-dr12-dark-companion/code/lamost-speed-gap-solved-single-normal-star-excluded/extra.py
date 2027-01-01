"""(1) Plant one type of star, fit another. (2) Heaviest normal star that could hide in the blue light."""
import csv,sys,numpy as np
import light as l
from mass import D,mag,EBV
ids=l.TW+l.PL
for a,b in(('A2','A6'),('A7','A2'),('F0','A7'),('F5','F7'),('F7','F5'),('G3','F7'),('G3','G5')):
    x=[l.fit((l.Y[i]+.1*l.hot[a])/1.1,[l.Y[j] for j in ids if j!=i],l.hot[b],3)[0]-l.fit(l.Y[i],[l.Y[j] for j in ids if j!=i],l.hot[b],3)[0] for i in ids];print(f'planted {a} at 0.10, looked for {b}: comes back {np.median(x):.3f} ({min(x):.3f} to {max(x):.3f})')
L=[r for r in csv.DictReader(open('light.csv')) if r['patterns']=='3'];ms={'A2':1.98,'A6':1.83,'A7':1.77,'F0':1.61,'F5':1.33,'F7':1.21,'G3':.99};o=np.array(sorted((ms[r['star']],float(r['target']),float(r['giants_sd']),float(r['giants_max'])) for r in L if r['star'] in ms))
m=np.arange(1,1.98,.01)
for nm,par in(('0.048',.43),('none',.3819)):
    MB=14.101-4.1*EBV-5*np.log10(100/par);r=10**(-.4*(mag(m,1)-MB));t,s,x=(np.interp(m,o[:,0],o[:,j]) for j in(1,2,3))
    print('zero point',nm,'giant M_B %.2f'%MB,': seen at 3 sd from',round(m[(r-t)/s>3][0],2),'; brighter than every false reading from',round(m[r>x][0],2))
print('B light of 1.04 alone/pair', [round(k*10**(-.4*(mag(1.04,1)-(14.101-4.1*EBV-5*np.log10(100/.43)))),3) for k in(1,2)])
# (3) Giant mass from catalogue gravities and the entry's radius (24.2 Suns at 2.62 kpc), moved to the corrected distance
R=24.2*.3819/.43
for n,lg in(('Gaia DR4',1.748),('LAMOST',2.293)):print(f'radius {R:.1f}, {n} log g {lg}: giant mass {10**(lg-4.438)*R*R:.2f}')
