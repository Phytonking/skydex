"""Final lists and chart data."""
import json,math,csv
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
P=json.load(open('cuc/f.json')); PC=json.load(open('cuc/pc.json')); known={'4364185160742355200','6773395220885433728','6403740339336883840'}; drop={'50839703979318272','1274622533970720256','4789639815016624640'}
T=[]
for p in P:
    i=p['b']['source_id']
    if p['eb'] or p['sk'] or i in known|drop or (i=='5944589059625227776' and p['sep']>1): continue
    if p['dv']>p['vesc']+3*4.74*math.hypot(F(p['b'],'pmra_error'),F(p['b'],'pmdec_error'))/F(p['a'],'parallax'): print('fast',i); continue
    nw=(p['c']-p['cwd'])/p['s'] if p['c']==p['c'] else float('nan'); q=F(PC[i],'pseudocolour')
    g='firm' if p['t']=='ultracool' and q<1.45 else 'probable' if p['t']=='unknown' and nw>2.5 and q<1.45 else 'triple' if i=='5944589059625227776' else None
    if g: p['g']=g; p['nw']=nw; p['pc']=q; p['epc']=F(PC[i],'pseudocolour_error'); T.append(p)
def ty(M):   # median type at this absolute G, from UltracoolSheet dwarfs with parallaxes
    import numpy as np; return np.interp(M,[13.5,14.45,15.1,15.8,16.17,16.82,17.19,17.95],[6,7,8,9,10,11,12,13])
nm=lambda t:('M%d'%round(t) if round(t)<10 else 'L%d'%(round(t)-10))
def name(r):
    a=F(r,'ra')-17.5*F(r,'pmra')/3.6e6/math.cos(math.radians(F(r,'dec'))); d=F(r,'dec')-17.5*F(r,'pmdec')/3.6e6; h=a/15; x=abs(d); return f"J{int(h):02d}{int(h%1*60):02d}{'+' if d>=0 else '-'}{int(x):02d}{int(x%1*60):02d}"
T.sort(key=lambda p:({'firm':0,'probable':1,'triple':2}[p['g']],-p['MB'])); fh=open('cuc/pairs.csv','w'); w=csv.writer(fh); w.writerow('name,group,companion_gaia_dr4,brighter_gaia_dr4,distance_pc,separation_arcsec,separation_au,G_bright,G_companion,abs_G_bright,abs_G_companion,type_from_brightness,bp_rp_measured,bp_rp_if_white_dwarf,sigma_from_white_dwarf,pseudocolour,pseudocolour_error,parallax_companion,parallax_error,parallax_bright,motion_difference_km_s,escape_speed_km_s,dr3_parallax'.split(','))
for p in T:
    a,b=p['a'],p['b']; w.writerow([name(b),p['g'],b['source_id'],a['source_id'],round(1000/F(a,'parallax'),1),round(p['sep'],2),round(p['au']),round(F(a,'phot_g_mean_mag'),2),round(F(b,'phot_g_mean_mag'),2),round(p['MA'],2),round(p['MB'],2),nm(ty(p['MB'])),round(p['c'],2),round(p['cwd'],2),round(p['nw'],1),round(p['pc'],2),round(p['epc'],2),round(F(b,'parallax'),2),round(F(b,'parallax_error'),2),round(F(a,'parallax'),2),round(p['dv'],1),round(p['vesc'],1),'yes' if F(p['g3'],'parallax')==F(p['g3'],'parallax') else 'no'])
fh.close(); import collections; print(collections.Counter(p['g'] for p in T))
L=list(csv.DictReader(open('cuc/pairs.csv'))); md='| Name | Companion, Gaia DR4 | Group | Distance (pc) | Apart (arcsec) | Apart (au) | Absolute G, bright / dim | Type near |\n| --- | --- | --- | --- | --- | --- | --- | --- |\n'+''.join(f"| {r['name']} | {r['companion_gaia_dr4']} | {r['group']} | {float(r['distance_pc']):.0f} | {r['separation_arcsec']} | {r['separation_au']} | {float(r['abs_G_bright']):.1f} / {float(r['abs_G_companion']):.1f} | {r['type_from_brightness']} |\n" for r in L); open('cuc/table.md','w').write(md); print(md)
o=csv.writer(open('cuc/chart.csv','w')); o.writerow(['group','abs_G_bright','bp_rp']); import random
C=json.load(open('cuc/c.json')); random.seed(1); S=[(F(r,'phot_g_mean_mag')+5*math.log10(F(r,'parallax'))-10,F(r,'bp_rp')) for r in C if F(r,'ruwe')<1.2]; S=[s for s in S if 11.5<s[0]<16.5 and 2<s[1]<5.6]
for s in random.sample(S,350): o.writerow(['Single red dwarfs',round(s[0],2),round(s[1],2)])
for p in T:
    if p['c']==p['c']: o.writerow(['These pairs, as measured',round(p['MA'],2),round(p['c'],2)]); o.writerow(['The same pairs if the companion were a white dwarf',round(p['MA'],2),round(p['cwd'],2)])
print('spread',min(float(r['distance_pc']) for r in L),max(float(r['distance_pc']) for r in L),'no dr3',sum(r['dr3_parallax']=='no' for r in L),min(float(r['separation_au']) for r in L),max(float(r['separation_au']) for r in L),'sigma max dplx',max(p['dplx'] for p in T))
