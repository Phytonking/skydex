"""Gaia DR4 speed against DESI speed: lithium stars and ordinary pool stars of the same brightness."""
import csv,numpy as np
from tap import tap
g={r['source_id']:r for r in csv.DictReader(open('d/g3.csv'))};L={}
for r in csv.DictReader(open('d/li.csv')):
    if r['source_id'] not in L or float(r['sn_r'] or 0)>float(L[r['source_id']]['sn_r'] or 0):L[r['source_id']]=r
P={r['source_id']:r for r in csv.DictReader(open('d/pool.csv')) if float(r['sn_r'] or 0)>45 and r['program']=='backup'};ids=sorted(P);rng=np.random.default_rng(3);ids=list(rng.choice(ids,min(5000,len(ids)),replace=False))
tap("SELECT source_id,phot_g_mean_mag,radial_velocity,radial_velocity_error,rv_nb_transits FROM gaiadr4.gaia_source WHERE radial_velocity IS NOT NULL AND phot_g_mean_mag BETWEEN 14 AND 15.8 AND source_id IN (%s)"%','.join(ids),'d/rvc.csv')
Z=[];
for r in csv.DictReader(open('d/rvc.csv')):d=float(r['radial_velocity'])-float(P[r['source_id']]['vrad']);Z.append((d,float(r['radial_velocity_error']),float(r['phot_g_mean_mag'])))
Z=np.array(Z);off=np.median(Z[:,0]);print('ordinary stars',len(Z),'Gaia minus DESI middle %.1f'%off)
z=(Z[:,0]-off)/np.hypot(Z[:,1],1.5);print('spread in errors %.2f; beyond 3: %.1f%%, beyond 4: %.1f%%'%(1.4826*np.median(abs(z)),100*(abs(z)>3).mean(),100*(abs(z)>4).mean()));f=Z[:,2]>15.2;print('fainter than 15.2:',f.sum(),'beyond 4: %.1f%%'%(100*(abs(z[f])>4).mean()),'off by more than 40 km/s: %.1f%%'%(100*(abs(Z[f,0]-off)>40).mean()))
for i,r in g.items():
    if r['radial_velocity'] and i in L:d=float(r['radial_velocity'])-float(L[i]['vrad'])-off;print(i,r['phot_g_mean_mag'][:5],'difference %.1f = %.1f errors'%(d,d/np.hypot(float(r['radial_velocity_error']),1.5)))
