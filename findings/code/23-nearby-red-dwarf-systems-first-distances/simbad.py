import json,csv,io,time,math,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
def tap(q):
    for k in range(4):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('http://simbad.idia.ac.za/simbad/sim-tap/sync',urllib.parse.urlencode(dict(request='doQuery',lang='adql',format='csv',query=q)).encode(),timeout=60).read().decode())))
        except Exception as e: err=e; time.sleep(3)
    return [{'ERR':repr(err)}]
N=json.load(open('nbr/new.json'))
def f(r):
    d=F(r,'dec'); a=F(r,'ra')-17.5*F(r,'pmra')/3.6e6/math.cos(math.radians(d)); d-=17.5*F(r,'pmdec')/3.6e6; r['j']=(a,d)
    return tap(f"select top 5 oid,main_id,otype,sp_type,plx_value,plx_bibcode,pmra,pmdec,nbref from basic where contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},0.0035))=1")
for r,s in zip(N,T(6).map(f,N)): r['sim']=s
json.dump(N,open('nbr/new2.json','w'))
err=[r for r in N if any('ERR' in s for s in r['sim'])]; none=[r for r in N if not r['sim']]; plx=[r for r in N if any(F(s,'plx_value')>20 for s in r['sim'])]; rest=[r for r in N if r not in err and r not in none and r not in plx]
print('err',len(err),'no SIMBAD object',len(none),'SIMBAD parallax>20',len(plx),'object but no such parallax',len(rest))
for lab,L in(('NONE',none),('REST',rest)):
    print('##',lab)
    for r in sorted(L,key=lambda r:-F(r,'parallax')): 
        p=F(r,'parallax'); print(r['source_id'],f"{F(r,'ra'):.4f} {F(r,'dec'):+.4f} {1000/p:.1f}pc ±{F(r,'parallax_error'):.2f} G{F(r,'phot_g_mean_mag'):.1f} MG{F(r,'phot_g_mean_mag')+5*math.log10(p)-10:.1f} c{F(r,'bp_rp'):.2f} pm{math.hypot(F(r,'pmra'),F(r,'pmdec')):.0f} ru{F(r,'ruwe'):.1f} ex{F(r,'astrometric_excess_noise'):.1f} v{r['visibility_periods_used']} g3{[(z['phot_g_mean_mag'][:4],z['parallax'][:5] if z['parallax'] else '-') for z in r['g3']]}",[(s['main_id'],s['otype'],s['sp_type'],s['plx_value'],s['nbref']) for s in r['sim']][:2])
