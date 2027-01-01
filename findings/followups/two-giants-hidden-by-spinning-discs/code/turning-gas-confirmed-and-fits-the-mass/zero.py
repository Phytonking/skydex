"""Speed of the whole system (centre of hydrogen 14 and nitrogen in the star's own mean spectrum), gas speeds against it, and chance tests"""
import csv,sys,numpy as np,load as L,orb as O,gas as G
from scipy.optimize import least_squares
R=list(csv.DictReader(open('gas.csv')))
for s in 'AB':
    t,x,v,A,S=G.setup(s); o=np.abs(x)>O.HALF[s]+3; w=1/S[o]**2; T=(A[o]*w).sum(0)/w.sum(0); z={}
    for k in ('H','N'):
        m=np.zeros(len(L.W),bool)
        for a,b in G.WN[k]: m|=(L.W>a)&(L.W<b)
        c=np.linspace(-1,1,m.sum()); f=lambda p:(p[0]+p[1]*c-sum(h*abs(p[2])*np.exp(-.5*(((L.W/l-1)*L.C-p[3])/p[4])**2) for l,h in G.LN[k])[m]-T[m])
        r=min((least_squares(f,[1,0,.2,g,sg],x_scale=[.1,.1,.1,10,20]) for g in (0,30,60) for sg in (30,100)),key=lambda r:r.cost); z[k]=r.x[3]
    q_=[(float(r['obs_time_rv'])-1802.5,float(r['radial_velocity'])) for r in csv.DictReader(open(f'd/{s}_rv.csv')) if r['radial_velocity'] not in('','NaN')]; a_=np.array(q_); xx=(a_[:,0]-O.MID[s]+O.PER[s]/2)%O.PER[s]-O.PER[s]/2; a_=a_[np.abs(xx)>O.HALF[s]]; p_=O.fit; import scipy.optimize as so; h_=so.least_squares(lambda p:a_[:,1]-p[0]-p[1]*O.kep(a_[:,0],O.PER[s],O.MID[s],p[2],p[3]),[30,40,0,0],loss='soft_l1',f_scale=4); print(s,'centre of the speeds in Gaia\'s own table: %.0f (swing %.0f)'%tuple(h_.x[:2]))
    g=z['N']; print(s,'system speed from hydrogen %.0f, from nitrogen %.0f, used %.0f km/s'%(z['H'],z['N'],g))
    Q=[r for r in R if r['star']==s and r['lines']=='HN']; d=np.array([float(r['days']) for r in Q]); u=np.array([float(r['gas_speed']) for r in Q])-g; gain=np.array([float(r['gain']) for r in Q]); k=(np.abs(d)<O.HALF[s])&(gain>25); cut=max(gain[np.abs(d)>O.HALF[s]+3]); print('  used: gain above 25, %d visits of %d in eclipse; outside eclipse %d of %d pass'%(k.sum(),(np.abs(d)<O.HALF[s]).sum(),(gain[np.abs(d)>O.HALF[s]+3]>25).sum(),(np.abs(d)>O.HALF[s]+3).sum()))
    d,u=d[k],u[k]; j=np.argsort(d); print('  ',[(round(a),round(b)) for a,b in zip(d[j],u[j])]); e=np.genfromtxt('entry/gas_speeds.csv',delimiter=',',names=True); e=e[e['star']==(1 if s=='A' else 2)]; df=[u[i]-e['gas_speed_km_s'][np.argmin(abs(e['days_from_mid_eclipse']-d[i]))] for i in range(len(d)) if min(abs(e['days_from_mid_eclipse']-d[i]))<1]; print('   ours minus the entry: median %.0f, scatter %.0f km/s (%d visits)'%(np.median(df),np.std(df),len(df)))
    co=np.corrcoef(d,u)[0,1]; rg=np.random.default_rng(1); n=sum(np.corrcoef(rg.permutation(d),u)[0,1]<=co for _ in range(100000)); print('   fall of the speed with time: correlation %.2f; shuffled dates do as well in %d of 100000'%(co,n))
    with open(f'p_{s}.csv','w') as h: h.write('days,speed\n'); [h.write('%.1f,%.0f\n'%(d[i],u[i])) for i in j]
