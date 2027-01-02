import json,math,sys; sys.path[:0]=['lib']; from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as E
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
U=json.load(open('dwd/e.json')); D=dict(a=1)
def near(p):   # wider members: same parallax and motion within 60000 au or 20 arcmin
    a=p['a']; r=min(50000/(1000/p['plx'])/3600,.33); px=p['plx']; 
    L=aq(f"select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{a['ra']},{a['dec']},{r:.4f})) and parallax between {px*.85} and {px*1.15} and parallax_over_error>5")
    o=[]
    for x in L:
        if x['source_id'] in(p['a']['source_id'],p['f']['source_id']): continue
        s=3600*math.hypot((F(x,'ra')-F(a,'ra'))*math.cos(math.radians(F(a,'dec'))),F(x,'dec')-F(a,'dec')); au=s*1000/px; dv=4.74*math.hypot(F(x,'pmra')-F(a,'pmra'),F(x,'pmdec')-F(a,'pmdec'))/px
        if abs(F(x,'parallax')-px)<4*F(x,'parallax_error')+.15 and dv<p['dv']+1.5+42.1*math.sqrt(2.5/au): o.append([x['source_id'],round(s,1),round(au),x['phot_g_mean_mag'],x['bp_rp'],x['parallax'],round(dv,2)])
    return o
with E(5) as x: W=list(x.map(lambda p:near(p),U))
for p,w in zip(U,W): p['wide']=w
json.dump(U,open('dwd/f.json','w'))
for p in U:
    a,f=p['a'],p['f']
    if p['wide'] or p['optical_pair']: print(a['source_id'],p['cls'],f"{p['sep']:.2f}\" plx {F(a,'parallax'):.2f}±{F(a,'parallax_error'):.2f} {F(f,'parallax'):.2f}±{F(f,'parallax_error'):.2f} dv{p['dv']:.1f}±{p['edv']:.1f} esc{42.1*math.sqrt(1.4/p['au']):.1f} ruwe {a['ruwe'][:4]} {f['ruwe'][:4]}",'OPTICAL' if p['optical_pair'] else '',p['wide'][:3])
