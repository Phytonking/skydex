import json,math,sys,numpy as np; sys.path.insert(0,'lib'); from aip_tap import aq
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
K=json.load(open('ucb/c.json')); ids=sorted({str(x['source_id']) for p in K for x in p['m'] if x.get('source_id')})
D={r['source_id']:r for i in range(0,len(ids),200) for r in aq("select source_id,phot_g_mean_mag,ruwe,ipd_frac_multi_peak,astrometric_params_solved from gaiadr3.gaia_source where source_id in ("+','.join(ids[i:i+200])+")")}
C={p['a']['source_id'] for p in json.load(open('ucb/cand.json'))}
V=[]
for p in K:
    a,f=p['a'],p['f']; g=[F(x,'phot_g_mean_mag') for x in(a,f)]; tot=-2.5*math.log10(sum(10**(-.4*x) for x in g)); i=[str(x.get('source_id')) for x in p['m']]; d=D.get(i[0]); one=i[0]==i[1] or 'None' in i
    ra=(F(f,'ra')-F(a,'ra'))*math.cos(math.radians(F(a,'dec')))*3.6e6; de=(F(f,'dec')-F(a,'dec'))*3.6e6; p['pa']=math.degrees(math.atan2(ra,de))%360; p['one3']=one
    # 0 = DR3 entry had the light of both, 1 = only the brighter star
    g3=F(d,'phot_g_mean_mag'); p['g3']=g3; p['lightpos']=(g3-tot)/(g[0]-tot) if one else float('nan'); p['cand']=a['source_id'] in C; mt=.17 if p['MA']<16 else .15; p['per']=math.sqrt(p['au']**3/mt)
    V.append(p)
for p in sorted(V,key=lambda p:(not p['cand'],p['sep'])):
    print(p['a']['source_id'],'cand' if p['cand'] else 'known',f"{p['sep']:.3f}\" PA{p['pa']:.0f} {1000/p['plx']:.0f}pc {p['au']:.1f}au ~{p['per']:.0f}y dr3 {'one' if p['one3'] else 'two'} G3 {p['g3']:.2f} A {F(p['a'],'phot_g_mean_mag'):.2f} F {F(p['f'],'phot_g_mean_mag'):.2f} pos {p['lightpos']:.2f} light {p['xa']/p['want']:.2f} ruwe3 {F(D.get(str(p['m'][0].get('source_id'))),'ruwe'):.1f} mp {F(D.get(str(p['m'][0].get('source_id'))),'ipd_frac_multi_peak'):.0f} {''.join('U' if u else '-' for u in p['u'])} vis {p['x'][0]['visibility_periods_used']}/{p['x'][1]['visibility_periods_used']}",'RES' if p['res'] else '',(p['sim'] or [['']])[0][0])
json.dump(V,open('ucb/d.json','w'))
