import json,csv,numpy as np
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
P=[]
for f in('triples_catalog','resolved_quads_500pc','triples_all_r_chance_score'):
    for r in csv.DictReader(open(f'tw/shar/{f}.csv')):
        for k in r:
            if k.endswith('_ra'):
                try: P.append((float(r[k]),float(r[k[:-3]+'_dec'])))
                except Exception: pass
P=np.array(P); print('Shariat stars',len(P))
Z=np.load('refs/eb/ids.npz'); EA=np.r_[Z['ra1'],Z['ra2']]; ED=np.r_[Z['de1'],Z['de2']]; o_=np.argsort(ED); EA,ED=EA[o_],ED[o_]
def hit(A,D,a,d,r=1.5):
    c=np.cos(np.radians(d)); return np.nanmin(np.hypot((A-a)*c,D-d))*3600<r
def heb(a,d,r=1.5):
    i,j=np.searchsorted(ED,[d-r/3600,d+r/3600]); return bool(len(EA[i:j]) and (np.hypot((EA[i:j]-a)*np.cos(np.radians(d)),ED[i:j]-d)*3600).min()<r)
X={(x['w']['source_id'],x['o']['source_id']):x for x in json.load(open('wd5/b4.json'))}; b1={x['w']['source_id'] for x in json.load(open('wd5/b1.json'))}
for x in json.load(open('wd5/b3.json')): X.setdefault((x['w']['source_id'],x['o']['source_id']),x)
mine={r['wd_gaia_dr4'] for r in csv.DictReader(open('wd5/companions.csv'))}
out=[];n=dict(shar=0,eb=0)
for k,x in X.items():
    w=x['w']; de=F(w,'dec'); dt=-1.5/3.6e6; a=F(w,'ra')+F(w,'pmra')*dt/np.cos(np.radians(de)); d=de+F(w,'pmdec')*dt
    if w['source_id'] in mine: continue
    if hit(P[:,0],P[:,1],a,d): n['shar']+=1; continue
    if heb(a,d): n['eb']+=1; continue
    out.append(x)
print(n,'left',len(out)); json.dump(out,open('wd5/b5.json','w'))
for x in sorted(out,key=lambda x:F(x['o'],'phot_g_mean_mag')): w,o=x['w'],x['o']; print(w['source_id'],f"{x['sep']:.1f}\" {x['au']:.0f}au {1000/F(o,'parallax'):.0f}pc MG{x['MG']:.1f} c{w['bp_rp'][:5]} plx{F(w,'parallax'):.2f}±{F(w,'parallax_error'):.2f}/{F(o,'parallax'):.2f} dv{x['dv']:.2f}/{x['ve']:.2f} host G{F(o,'phot_g_mean_mag'):.1f} ru{F(o,'ruwe'):.1f}",'FIRSTPLX' if w['source_id'] in b1 else '')
