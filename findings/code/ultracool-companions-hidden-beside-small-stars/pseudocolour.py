import json,math,sys; sys.path[:0]=['lib']; from aip_tap import aq
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
P=json.load(open('cuc/f.json')); ids=sorted({p['b']['source_id'] for p in P}|{'4548303300550138112','3712955457380322048'}); O={}
for i in range(0,len(ids),50):
    for r in aq("select source_id,pseudocolour,pseudocolour_error,nu_eff_used_in_astrometry,ipd_frac_multi_peak,ipd_gof_harmonic_amplitude from gaiadr4.gaia_source where source_id in ("+','.join(ids[i:i+50])+")"): O[r['source_id']]=dict(r)
json.dump(O,open('cuc/pc.json','w'))
for i in('4548303300550138112','3712955457380322048'): print(i,O.get(i))
for p in sorted(P,key=lambda p:F(O.get(p['b']['source_id'],{}),'pseudocolour')):
    o=O.get(p['b']['source_id'],{}); new=not(p['eb'] or p['sk']); print(p['b']['source_id'],f"{F(o,'pseudocolour'):.3f}±{F(o,'pseudocolour_error'):.3f} MB{p['MB']:.1f} MA{p['MA']:.1f} sep{p['sep']:.2f}",p['t'],'NEW' if new else '',sorted({f.split('/')[-1] for f in p['sk'] if 'beside' in f or 'j1946' in f}))
