"""Own times and relative depths of every TESS eclipse; clock check."""
import numpy as np,csv
from scipy.optimize import least_squares
from abs import load
from geo import *
TB=[(r['Fam.'],int(r['Cycle']),float(r['BJD_TDB (Mid-Eclipse)'])-2457000,float(r['O - C (min)'])) for r in csv.DictReader(open('entry/table_4_timings.csv'))] if 0 else [(l[1],int(l[2]),float(l[3])-2457000,float(l[5])) for l in csv.reader(open('entry/table_4_timings.csv')) if l and l[0].isdigit()]
K={56:86.2,57:86.25,76:88.1,83:87.2,84:87.1};o=[]
for s in K:
    t,f,b,F,m=load(s);lv=np.median(f);i=np.argmin(abs(I-K[s]))
    for fam,c,T0,oc in TB:
        if not t[0]<T0<t[-1]:continue
        k=abs(t-T0)<.75;n=max(1,int(round(.02/np.median(np.diff(t)))));x,y=t[k]-T0,f[k]/lv;q=len(x)//n*n;x=x[:q].reshape(-1,n).mean(1);y=np.median(y[:q].reshape(-1,n),1)
        r=least_squares(lambda p:(y-p[1]-p[2]*x-p[4]*x*x+p[3]*L(i,x-p[0])/MID[i])/.0007,[0,1,0,.018,0],loss='soft_l1',x_scale=[.01,.001,.001,.001,.001]);e=np.sqrt(np.linalg.inv(r.jac.T@r.jac)[0,0]*max(1,2*r.cost/(len(x)-5)));o.append((s,fam,c,r.x[0]*1440,e*1440,r.x[3],oc));print('sector %d %s%d ours minus finding %+.1f +- %.1f min, lost share of the blend %.4f, off the finding\'s clock %+.1f min'%(*o[-1][:6],oc+r.x[0]*1440))
d=np.array([v[3] for v in o]);print('difference: median %+.1f, scatter %.1f min'%(np.median(d),1.48*np.median(abs(d-np.median(d)))))
w={s:np.median([v[5] for v in o if v[0]==s]) for s in K};print('light lost against sector 56:',{s:round(w[s]/w[56],3) for s in K},'finding:',{s:round(v/.2363,3) for s,v in {56:.2363,57:.2397,76:.3554,83:.2985,84:.294}.items()})
