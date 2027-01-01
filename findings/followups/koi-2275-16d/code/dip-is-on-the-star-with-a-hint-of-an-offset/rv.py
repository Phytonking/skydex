"""Swing of the star at the clock of the dips, from Gaia DR4's single speeds (round orbit)."""
import csv,numpy as np
v=np.array([(float(r['obs_time_rv'])-1802.5+2457000-2455687.085,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in csv.DictReader(open('d/EPOCH_PARAMETERS_RVS_SINGLE.csv')) if r['radial_velocity'] not in('','NaN')])
k=abs(v[:,1]-np.median(v[:,1]))<40;t,x,e=v[k].T;e=np.hypot(e,2);P=15.7454;f=lambda x,t:np.linalg.lstsq(np.c_[np.ones(len(t)),np.sin(2*np.pi*t/P),np.cos(2*np.pi*t/P)]/e[:,None],x/e,rcond=None)[0]
p=f(x,t);K=np.hypot(*p[1:]);r=np.random.default_rng(1);s=np.array([np.hypot(*f(x[i],t)[1:]) for i in (r.permutation(len(x)) for _ in range(3000))]);print('speeds used %d of %d (two more than 40 km/s off left out), swing %.1f km/s, shuffled dates give %.1f in the middle and %.1f at 95%%'%(len(x),len(v),K,np.median(s),np.percentile(s,95)))
for k0 in(4,6,8):
    o=[]
    for _ in range(1500):i=r.permutation(len(x));h=r.uniform(0,6.28);o.append(np.hypot(*f(x[i]+k0*np.sin(2*np.pi*t/P+h),t)[1:]))
    print('  planted swing %d km/s (%.0f Jupiters): smaller than seen in %.1f%%'%(k0,k0*1000/28.43*(P/365.25)**(1/3)*1.25**(2/3),100*np.mean(np.array(o)<=K)))
