import json,math,numpy as np
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
S=json.load(open('irg/b.json')); t=json.load(open('irf/berg.json')); B={x['Gaia']:x for k in('J_ApJ_934_36_table2','J_ApJ_934_36_table3','J_ApJ_934_36_table4') for x in t[k] if 'Gaia' in x}; Bp=[(float(x['_RA']),float(x['_DE'])) for k in t for x in t[k] if x.get('_RA','').replace('.','').isdigit()]
n=0
for r in S:
    G=F(r,'phot_g_mean_mag'); cd=math.cos(math.radians(F(r,'dec'))); r['c']={}
    for x in r.get('ps1') or []:
        if 'ERR' in x or F(x,'_r')>.7 or not abs(F(x,'rmag')-G)<.8: continue
        r['c']['PS1']=dict(g=F(x,'gmag'),r=F(x,'rmag'),i=F(x,'imag'),z=F(x,'zmag'),er=F(x,'e_rmag'),ei=F(x,'e_imag'),ez=F(x,'e_zmag')); break
    for z in sorted(r['nsc'],key=lambda z:-F(z,'ndet')):
        if 'ERR' in z: continue
        v={k:(F(z,k+'mag') if F(z,k+'mag')<50 else float('nan')) for k in 'griz'}
        dt=2000+(F(z,'mjd')-51544.5)/365.25-2017.5; off=math.hypot((F(z,'ra')-F(r,'ra'))*3600*cd-dt*F(r,'pmra')/1000,(F(z,'dec')-F(r,'dec'))*3600-dt*F(r,'pmdec')/1000)
        if off>.5 or not (abs(v['r']-G)<.8 or abs(v['g']-G)<1.3): continue
        r['c']['NSC']=dict(v,er=F(z,'rerr'),ei=F(z,'ierr'),ez=F(z,'zerr')); break
    r['known']=r['source_id'] in B or any(abs(F(r,'dec')-d)<.003 and abs(F(r,'ra')-a)*cd<.003 for a,d in Bp)
    s=0
    for k,c in r['c'].items():
        ri=c['r']-c['i']; iz=c['i']-c['z']; e=math.hypot(c['er'],c['ei'],.02)
        if ri<-e or (ri<.2 and iz<-.1): s+=1
    r['s']=s
json.dump(S,open('irg/c.json','w'))
print('with magnitudes',sum(bool(r['c']) for r in S),'flag',sum(r['s']>0 for r in S),'of known',sum(r['known'] for r in S),'flagged',sum(r['known'] and r['s']>0 for r in S))
for r in sorted([r for r in S if r['s'] and not r['known']],key=lambda r:-r['MG']):
    p=F(r,'parallax'); print(r['source_id'],f"{F(r,'ra'):.4f} {F(r,'dec'):+.4f} {1000/p:.0f}pc sn{p/F(r,'parallax_error'):.0f} G{F(r,'phot_g_mean_mag'):.2f} M{r['MG']:.2f} grp{r['grp']:.2f} pm{F(r,'pm'):.0f}",{k:f"g-r{c['g']-c['r']:.2f} r-i{c['r']-c['i']:.2f}±{math.hypot(c['er'],c['ei']):.2f} i-z{c['i']-c['z']:.2f}±{math.hypot(c['ei'],c['ez']):.2f}" for k,c in r['c'].items()})
