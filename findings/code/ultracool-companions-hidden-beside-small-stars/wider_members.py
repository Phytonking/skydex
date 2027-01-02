"""Wider members: other DR4 stars within 20,000 au with the same parallax and motion."""
import json,csv,math
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
C={r['source_id']:r for r in json.load(open('cuc/c.json'))}; A={r['source_id']:r for r in json.load(open('cuc/a.json'))}; A.update(C)
for l in csv.DictReader(open('cuc/pairs.csv')):
    a=C[l['brighter_gaia_dr4']]; p=F(a,'parallax'); cd=math.cos(math.radians(F(a,'dec')))
    for i,r in A.items():
        if i in(l['brighter_gaia_dr4'],l['companion_gaia_dr4']) or abs(F(r,'dec')-F(a,'dec'))>20*p/3600: continue
        s=math.hypot((F(r,'ra')-F(a,'ra'))*cd,F(r,'dec')-F(a,'dec'))*3600; au=s*1000/p
        if au<20000 and abs(F(r,'parallax')-p)<4*math.hypot(F(r,'parallax_error'),F(a,'parallax_error'))+.3:
            dv=4.74*math.hypot(F(r,'pmra')-F(a,'pmra'),F(r,'pmdec')-F(a,'pmdec'))/p
            if dv<1.5*42.1*math.sqrt(.5/au)+2: print(l['name'],i,f"sep {s:.1f} {au:.0f}au dv {dv:.2f} plx {F(r,'parallax'):.2f} vs {p:.2f} MG {F(r,'phot_g_mean_mag')+5*math.log10(p)-10:.1f} c {r.get('bp_rp')}")
