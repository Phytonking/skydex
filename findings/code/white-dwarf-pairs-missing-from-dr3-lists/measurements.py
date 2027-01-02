import json,math,csv,random,sys; sys.path.insert(0,'lib'); from aip_tap import aq
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
U=json.load(open('dwd/r.json')); random.seed(2)
RD=[r for lo in(20,140,200) for r in aq(f"select phot_g_mean_mag,parallax,pseudocolour,pseudocolour_error from gaiadr4.gaia_source where parallax>8 and parallax_over_error>30 and ra between {lo} and {lo+6} and bp_rp>2.3 and ruwe<1.2 and pseudocolour is not null and abs(b)>20 and phot_g_mean_mag+5*log10(parallax)-10>10.5")]
W=[r for r in json.load(open('dwd/a.json')) if F(r,'bp_rp')<1.6 and F(r,'ruwe')<1.1 and F(r,'pseudocolour')==F(r,'pseudocolour') and abs(F(r,'b'))>20 and F(r,'parallax')/F(r,'parallax_error')>20]
MG=lambda r:F(r,'phot_g_mean_mag')+5*math.log10(F(r,'parallax'))-10; print(len(RD),len(W))
import numpy as np; q=lambda L:np.round(np.nanpercentile([F(r,'pseudocolour') for r in L],[1,5,50,95,99]),2)
sel=lambda L,lo,hi:[r for r in L if lo<MG(r)<hi]
for lo,hi in((10.5,12),(12,13.5),(13.5,15),(15,16)): print(lo,hi,'WD',q(sel(W,lo,hi)),'RD',q(sel(RD,lo,hi)) if sel(RD,lo,hi) else '')
def name(r):
    a=F(r,'ra')-17.5*F(r,'pmra')/3.6e6/math.cos(math.radians(F(r,'dec'))); d=F(r,'dec')-17.5*F(r,'pmdec')/3.6e6; h=a/15; x=abs(d); return f"J{int(h):02d}{int(h%1*60):02d}{'+' if d>=0 else '-'}{int(x):02d}{int(x%1*60):02d}"
for p in U:
    bad=F(p['f'],'ruwe')>2 or p['optical_pair']; p['g']='doubtful' if bad else {'firm':'firm'}.get(p['cls'],'probable'); p['name']=name(p['a'])
U.sort(key=lambda p:({'firm':0,'probable':1,'doubtful':2}[p['g']],-p['plx']))
H='name,group,brighter_gaia_dr4,fainter_gaia_dr4,ra_2017.5,dec_2017.5,distance_pc,separation_arcsec,separation_au,G_bright,G_faint,abs_G_bright,abs_G_faint,bp_rp_bright,bp_rp_faint,pseudocolour_bright,pseudocolour_faint,parallax_bright,parallax_bright_error,parallax_faint,parallax_faint_error,motion_bright_mas_yr,motion_difference_km_s,motion_difference_error,escape_speed_km_s,dr3_parallax_bright,dr3_parallax_faint,in_gaia_resolved_pair_table,in_gaia_optical_pair_table'.split(',')
w=csv.writer(fh:=open('dwd/pairs.csv','w')); w.writerow(H); n=lambda x,d:'' if x!=x else round(x,d)
for p in U:
    a,f=p['a'],p['f']; w.writerow([p['name'],p['g'],a['source_id'],f['source_id'],n(F(a,'ra'),6),n(F(a,'dec'),6),n(1000/p['plx'],1),n(p['sep'],2),round(p['au']),n(F(a,'phot_g_mean_mag'),2),n(F(f,'phot_g_mean_mag'),2),n(p['MA'],2),n(p['MF'],2),n(F(a,'bp_rp'),2),n(F(f,'bp_rp'),2),n(F(a,'pseudocolour'),2),n(F(f,'pseudocolour'),2),n(F(a,'parallax'),2),n(F(a,'parallax_error'),2),n(F(f,'parallax'),2),n(F(f,'parallax_error'),2),round(math.hypot(F(a,'pmra'),F(a,'pmdec'))),n(p['dv'],1),n(p['edv'],1),n(42.1*math.sqrt(1.4/p['au']),1),n(p['p3'][0][0],2),n(p['p3'][1][0],2),'yes' if p['nss_resolved_pair'] else 'no','yes' if p['optical_pair'] else 'no'])
fh.close(); import collections; G=[p for p in U if p['g']!='doubtful']; print(collections.Counter(p['g'] for p in U),'no DR3 plx for >=1',sum(any(x!=x for x,_ in p['p3']) for p in G),'usable (>5) for both',sum(all(x==x and x/e>5 for x,e in p['p3']) for p in G),'res table',sum(p['nss_resolved_pair'] for p in G),'sep',min(p['sep'] for p in G),max(p['sep'] for p in G),'au',min(p['au'] for p in G),max(p['au'] for p in G),'pc',1000/max(p['plx'] for p in G),1000/min(p['plx'] for p in G),[x for x,c in collections.Counter(p['name'] for p in U).items() if c>1])
o=csv.writer(fh:=open('dwd/chart.csv','w')); o.writerow(['group','abs_G','pseudocolour'])
for g,L in(('Single white dwarfs',random.sample(sel(W,10.5,15.9),320)),('Single red dwarfs',random.sample(sel(RD,10.5,15.9),min(200,len(sel(RD,10.5,15.9)))))):
    for r in L: o.writerow([g,round(MG(r),2),round(F(r,'pseudocolour'),3)])
for p in G:
    if p['sep']>=.75:
        for k,l in(('a','Brighter star of a pair'),('f','Fainter star of a pair')): o.writerow([l,round(MG(p[k]),2),round(F(p[k],'pseudocolour'),3)])
fh.close()
open('dwd/table.md','w').write('| Name | Group | Distance (pc) | Apart (arcsec) | Apart (au) | Absolute G | Gaia DR4, brighter star |\n| --- | --- | --- | --- | --- | --- | --- |\n'+''.join(f"| {p['name']} | {p['g']} | {1000/p['plx']:.0f} | {p['sep']:.2f} | {p['au']:.0f} | {p['MA']:.1f} / {p['MF']:.1f} | {p['a']['source_id']} |\n" for p in U if p['g']!='doubtful')); json.dump(U,open('dwd/u.json','w'))
