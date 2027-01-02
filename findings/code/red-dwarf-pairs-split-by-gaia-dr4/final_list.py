import json,math,csv,collections,random,numpy as np,runpy
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
P=json.load(open('rdp/i.json')); C=[p for p in P if p['g']=='confirmed' and 'True' not in p['unr']]; print('final',len(C),'linked',sum(p['mult'] for p in C)); 
def name(r):
    a,d=r; h=a/15; x=abs(d); return f"J{int(h):02d}{int(h%1*60):02d}{'+' if d>=0 else '-'}{int(x):02d}{int(x%1*60):02d}"
sid=lambda p:next((s[0] for s in p['sim']),'')
C.sort(key=lambda p:-p['plx'])
q=lambda f:np.round(np.nanpercentile([f(p) for p in C],[0,16,50,84,100]),2)
for n,f in(('dist',lambda p:1000/p['plx']),('sep',lambda p:p['sep']),('au',lambda p:p['au']),('MA',lambda p:p['MA']),('MF',lambda p:p['MF']),('q',lambda p:p['q']),('xa',lambda p:p['xa']),('ruweF',lambda p:F(p['f'],'ruwe')),('pm',lambda p:math.hypot(F(p['a'],'pmra'),F(p['a'],'pmdec'))),('dplx',lambda p:abs(F(p['a'],'parallax')-F(p['f'],'parallax'))/math.hypot(F(p['a'],'parallax_error'),F(p['f'],'parallax_error')))): print(n,q(f))
print('DR3 none for at least one',sum(any(x!=x for x,_ in p['p3']) for p in C),'neither',sum(all(x!=x for x,_ in p['p3']) for p in C),'DR3 one source only',sum(not all(p['d3']) or p['d3'][0]==p['d3'][1] for p in C)); print('no SIMBAD',sum(not p['sim'] for p in C),'within 50 pc',sum(p['plx']>20 for p in C)); print('MF>14.3',sum(p['MF']>14.3 for p in C))
w=csv.writer(fh:=open('rdp/pairs.csv','w')); w.writerow('name,simbad_name,brighter_gaia_dr4,fainter_gaia_dr4,ra_2017.5,dec_2017.5,distance_pc,separation_arcsec,separation_au,G_bright,G_faint,abs_G_bright,abs_G_faint,bp_rp_blend,parallax_bright,parallax_bright_error,parallax_faint,parallax_faint_error,motion_difference_km_s,escape_speed_km_s,extra_light_expected,extra_light_seen,linked_in_gaia_multiplicity_table,astrometry_origin_bright,astrometry_origin_faint'.split(','))
r=lambda x,n:'' if x!=x else round(x,n)
for p in C:
    a,f=p['a'],p['f']; w.writerow([name(p['j']),sid(p),a['source_id'],f['source_id'],r(F(a,'ra'),6),r(F(a,'dec'),6),r(1000/p['plx'],1),r(p['sep'],2),r(p['au'],0),r(F(a,'phot_g_mean_mag'),2),r(F(f,'phot_g_mean_mag'),2),r(p['MA'],2),r(p['MF'],2),r(F(a,'bp_rp'),2),r(F(a,'parallax'),2),r(F(a,'parallax_error'),2),r(F(f,'parallax'),2),r(F(f,'parallax_error'),2),r(p['dv'],1),r(42.1*math.sqrt(1.5/p['au']),1),r(p['want'],3),r(p['xa'],3),'yes' if p['mult'] else 'no',*p['org']])
fh.close()
for p in C[:28]: print(name(p['j']),sid(p),f"{1000/p['plx']:.1f}pc {p['sep']:.2f}\" {p['au']:.0f}au M{p['MA']:.1f}/{p['MF']:.1f} q{p['q']:.2f} mult{p['mult']} {[tuple(s[1:]) for s in p['sim']][:2]}",p['a']['source_id'])
json.dump(C,open('rdp/j.json','w'))
import importlib.util,sys; s=importlib.util.spec_from_file_location('a','rdp/a.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
print('chance under 1.5 arcsec',[sum(x[2]<1.5 for x in m.pairs(*d)) for d in((30,0),(0,30),(60,0),(0,60),(45,45),(45,-45))])
