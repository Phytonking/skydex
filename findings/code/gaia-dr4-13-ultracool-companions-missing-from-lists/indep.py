import json,sys,csv,io,numpy as np; sys.path[:0]=['lib','run']; sys.argv=['x','0']
import importlib.util,urllib.parse,urllib.request,time
from viz import viz; from concurrent.futures import ThreadPoolExecutor as TP
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
def tap(q):
    for k in range(3):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('https://datalab.noirlab.edu/tap/sync',urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode(),timeout=100).read().decode())))
        except Exception as e: err=repr(e)[:80]; time.sleep(3)
    return [{'ERR':err}]
L={x['d']['source_id']:x for x in json.load(open('new4/fl2.json'))}
W='5249745436530013824 571831365971285504 210417667671898368 4704688557356773376 3402171177165530112 492483631882723712 3115658238179076736 3725933027484694656 3623437275096400640 3749191920364231168 5383323794198148224 3071028889407882368 5640849316010322432 5443893385806317440 581485730896673408'.split()
T={'ls_dr10.tractor':'ra,dec,type,dered_mag_g,dered_mag_r,dered_mag_i,dered_mag_z,snr_z,ref_id,ref_epoch','ls_dr9.tractor':'ra,dec,type,dered_mag_g,dered_mag_r,dered_mag_z,snr_z,ref_id','nsc_dr2.object':'ra,dec,gmag,rmag,imag,zmag,ymag,pmra,pmraerr,pmdec,pmdecerr,ndet,mjd,fwhm','des_dr2.main':'ra,dec,mag_auto_g,mag_auto_r,mag_auto_i,mag_auto_z,mag_auto_y'}
def one(i):
    x=L[i]; d=x['d']; h=x['h']; a,de=F(d,'ra'),F(d,'dec'); c=np.cos(np.radians(de)); o=[f"## {i} {x['sep']:.2f}\" from host, PA {np.degrees(np.arctan2((a-F(h,'ra'))*c,de-F(h,'dec')))%360:.0f}"]
    for t,cols in T.items():
        r_=3.5/3600
        for r in tap(f"select {cols} from {t} where ra between {a-r_/c} and {a+r_/c} and dec between {de-r_} and {de+r_}"):
            if 'ERR' in r: o.append(f'   {t} {r}'); continue
            hs=np.hypot((F(r,'ra')-F(h,'ra'))*c,F(r,'dec')-F(h,'dec'))*3600; q=np.hypot((F(r,'ra')-a)*c,F(r,'dec')-de)*3600
            if q<1.3: o.append(f"   {t} d={q:.2f}\" (host {hs:.1f}\") "+str({k:v[:8] for k,v in r.items() if v and k not in('ra','dec')}))
    return o
with TP(5) as ex:
    for o in ex.map(one,W): print('\n'.join(o),flush=True)
