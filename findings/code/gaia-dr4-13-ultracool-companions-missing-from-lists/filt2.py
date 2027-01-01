import json,sys,csv,io,urllib.request,urllib.parse,numpy as np; sys.path[:0]=['lib','run']; from aip_tap import aq; from viz import viz; from concurrent.futures import ThreadPoolExecutor as TP
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
L=json.load(open('new4/fl.json')); ids=[x['d']['source_id'] for x in L]; S=','.join(ids)
def tq(q):
    try: return aq(q)
    except Exception as e: print('ERR',q[:60],repr(e)[:120]); return []
rp={}
for r in tq(f"select source_id,source_id_secondary,solution_type,separation from gaiadr4.nss_resolved_pair where source_id in ({S})")+tq(f"select source_id,source_id_secondary,solution_type,separation from gaiadr4.nss_resolved_pair where source_id_secondary in ({S})"): rp[r['source_id']]=rp[r['source_id_secondary']]=r['solution_type']
gb={}
for a,b in(('source_id1','source_id2'),('source_id2','source_id1')):
    for r in tq(f"select source_id1,source_id2,group_id from gaiadr4.gbms_multiples where {a} in ({S})"): gb[r[a]]=r[b]
def sim(q):
    for _ in range(3):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('http://simbad.idia.ac.za/simbad/sim-tap/sync',urllib.parse.urlencode(dict(request='doQuery',lang='adql',format='csv',query=q)).encode(),timeout=50).read().decode())))
        except Exception as e: err=e
    return [{'main_id':'ERR'}]
def one(x):
    d,h=x['d'],x['h']; i=d['source_id']; a,de=F(d,'ra'),F(d,'dec'); dt=-1.5/3.6e6; A=a+F(d,'pmra')*dt/np.cos(np.radians(de)); De=de+F(d,'pmdec')*dt; c=np.cos(np.radians(de)); o=dict(rp=rp.get(i),gb=gb.get(i)); w=.7/3600
    try: r=[z for z in aq(f"select source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag from gaiadr3.gaia_source where ra between {A-w/c} and {A+w/c} and dec between {De-w} and {De+w}") if abs(F(z,'phot_g_mean_mag')-F(d,'phot_g_mean_mag'))<1]
    except Exception as e: r=[{'parallax':'ERR'}]
    o['dr3']='noDR3' if not r else (r[0].get('parallax') or 'noplx')[:6]+'±'+str(r[0].get('parallax_error'))[:4]; o['id3']=r[0].get('source_id') if r else None
    for k,cat,rs in(('WDS','B/wds/wds',max(12,x['sep']+6)),('MSC','J/ApJS/235/6/catalog',max(12,x['sep']+6)),('K22','J/A+A/657/A7/tablea3',2.5),('GCNS','J/A+A/649/A6/table3',2.5),('Kiwy','J/AJ/164/3',6)):
        try:
            V=[r for t,v in viz(cat,f'&-c={a}+{de}&-c.rs={rs:.0f}&-out.add=_r',20).items() for r in v]
            if k=='K22': V=[r for r in V if r.get('EDR3-Source')!=r.get('EDR3-Parent') and r.get('EDR3-Source') in(o['id3'],i)]
            if k=='WDS': V=[(r.get('WDS'),r.get('Disc'),r.get('Comp'),r.get('sep2'),r.get('mag2')) for r in V]
            elif k=='MSC': V=[(r.get('ID'),r.get('m_ID'),r.get('Sep'),r.get('Vmag')) for r in V]
            else: V=len(V)
            if V: o[k]=V
        except Exception as e: o[k]='ERR'
    sb=sim(f"select main_id,otype,sp_type,ra,dec from basic where contains(point('ICRS',ra,dec),circle('ICRS',{a},{de},{(x['sep']+3)/3600}))=1")
    o['SIM']=[(z.get('main_id'),z.get('otype'),z.get('sp_type'),round(float(np.hypot((F(z,'ra')-a)*c,F(z,'dec')-de)*3600),1)) for z in sb]; x['o']=o; return x
with TP(5) as ex:
    for x in ex.map(one,L):
        d,h,o=x['d'],x['h'],x['o']
        print(f"{d['source_id']} {F(d,'ra'):.5f} {F(d,'dec'):.5f} G{F(d,'phot_g_mean_mag'):.1f} MG{x['MG']:.1f} plx {F(d,'parallax'):.2f}±{F(d,'parallax_error'):.2f} | {h['source_id']} G{F(h,'phot_g_mean_mag'):.1f} plx {F(h,'parallax'):.2f} ru{F(h,'ruwe'):.1f} {x['sep']:.1f}\" {x['au']:.0f}au dv {x['dv']:.2f}±{x['ev']:.2f}/{x['ve']:.2f} | {o['dr3']} | "+' '.join(f'{k}={v}' for k,v in o.items() if v and k not in('dr3','id3')),flush=True)
json.dump(L,open('new4/fl2.json','w'),default=str)
