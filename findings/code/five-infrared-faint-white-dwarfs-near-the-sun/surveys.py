import json,sys,math,csv,io,time,numpy as np,urllib.request,urllib.parse; sys.path[:0]=['lib','run']
from viz import viz; from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
N=[r for r in json.load(open('cwd/n2.json')) if r['k']!='dr3 motion']; print(len(N),flush=True)
def dl(q):
    for k in range(4):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('https://datalab.noirlab.edu/tap/sync',urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode(),timeout=90).read().decode())))
        except Exception as e: er=e; time.sleep(2)
    return [{'ERR':repr(er)[:120]}]
def meas(r):
    pm=F(r,'pm'); rad=max(1.5,pm*4.5/1000+.6)/3600; t=2016.5-2017.5; d=F(r,'dec')+t*F(r,'pmdec')/3.6e6; a=F(r,'ra')+t*F(r,'pmra')/3.6e6/math.cos(math.radians(d))
    ob=dl(f"select id from nsc_dr2.object where 't'=q3c_radial_query(ra,dec,{a},{d},{rad})")
    if not ob or 'ERR' in ob[0]: return ob
    l=','.join("'"+o['id']+"'" for o in ob[:20]); return dl(f"select objectid,mjd,filter,ra,raerr,dec,decerr,mag_auto,magerr_auto from nsc_dr2.meas where objectid in ({l})")
def ps(r):
    if F(r,'dec')<-30.5: return []
    dt=2017.5-2012; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; a=F(r,'ra')-dt*F(r,'pmra')/3.6e6/math.cos(math.radians(d))
    try: return [x for v in viz('II/349/ps1',f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+"&-c.rs=2",6).values() for x in v]
    except Exception as e: return [{'ERR':repr(e)[:80]}]
with T(6) as ex:
    for r,v in zip(N,ex.map(meas,N)): r['meas']=v
print('meas err',sum(bool(r['meas']) and 'ERR' in r['meas'][0] for r in N),flush=True); json.dump(N,open('cwd/g.json','w'))
with T(6) as ex:
    for r,v in zip(N,ex.map(ps,N)): r['ps1']=v
print('ps1',sum(bool(r['ps1']) for r in N),'err',sum(bool(r['ps1']) and 'ERR' in r['ps1'][0] for r in N)); json.dump(N,open('cwd/g.json','w'))
