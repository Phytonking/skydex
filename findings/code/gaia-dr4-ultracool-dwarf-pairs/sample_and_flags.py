import json,math,importlib.util,numpy as np,collections
s=importlib.util.spec_from_file_location('a','rdp/a.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
def sel(P): return [x for x in P if m.MG[x[0]]>14.3 and x[5]<42.1*math.sqrt(.2/x[4])+3*x[6]]
P=sel(m.pairs(0,0)); print('pairs',len(P),'chance',[len(sel(m.pairs(*d))) for d in((30,0),(0,30),(60,0),(0,60),(45,45),(45,-45))])
O=[dict(a=m.A[a],f=m.A[f],sep=s,plx=p,au=au,dv=dv,edv=e,MA=m.MG[a],MF=m.MG[f]) for a,f,s,p,au,dv,e in P]; json.dump(O,open('ucb/a.json','w')); print(np.histogram([p['sep'] for p in O],[.15,.3,.5,.75,1,1.5,3,10]))
import sys; sys.path.insert(0,'lib'); from flags import flags; from dr3pos import *; from aip_tap import aq
ids=[p[k]['source_id'] for p in O for k in 'af']; f=flags(ids); M=dr3fast([p[k] for p in O for k in 'af']); eb,S=lists()
pc={r['source_id']:r for i in range(0,len(ids),200) for r in aq("select source_id,pseudocolour,pseudocolour_error,phot_g_mean_flux,phot_bp_mean_flux,phot_rp_mean_flux,visibility_periods_used,b from gaiadr4.gaia_source where source_id in ("+','.join(ids[i:i+200])+")")}
res={frozenset((r['source_id'],r['source_id_secondary'])) for r in aq("select source_id,source_id_secondary from gaiadr4.nss_resolved_pair where source_id in ("+','.join(ids)+") or source_id_secondary in ("+','.join(ids)+")")}
for p in O:
    p['m']=[(M[p[k]['source_id']] or [{}])[0] for k in 'af']; p['fl']=[f.get(p[k]['source_id']) for k in 'af']; p['x']=[pc.get(p[k]['source_id']) for k in 'af']; i=[int(x.get('source_id') or 0) for x in p['m']]; p['eb']=i[0]!=i[1] and eb.get(i[0])==i[1]; p['sh']=any(str(i[1]) in t[2] for t in S.get(i[0],[])) and i[0]!=i[1]; p['res']=frozenset((p['a']['source_id'],p['f']['source_id'])) in res
json.dump(O,open('ucb/b.json','w'))
for p in sorted(O,key=lambda p:-p['plx']):
    u=''.join('U' if x and x['unreliable'] else '-' for x in p['fl'])
    print(p['a']['source_id'],p['f']['source_id'],f"{1000/p['plx']:.0f}pc {p['sep']:.2f}\" {p['au']:.0f}au M{p['MA']:.1f}/{p['MF']:.1f} c{F(p['a'],'bp_rp'):.2f}/{F(p['f'],'bp_rp'):.2f} pc{F(p['x'][0],'pseudocolour'):.2f}/{F(p['x'][1],'pseudocolour'):.2f} {u} b{F(p['x'][0],'b'):.0f} dv{p['dv']:.1f}",'EB' if p['eb'] else 'SH' if p['sh'] else '','RES' if p['res'] else '')
