import json,math,sys,csv,io,time,urllib.request,urllib.parse; sys.path[:0]=['run']; from viz import viz
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
drop={'6734058405705978368':'g-r 1.5','5035963336266515968':'r-i +0.3','4768450851559548672':'on Skydex (R. Simon)'}
P=[r for r in json.load(open('irg/pass.json')) if r['source_id'] not in drop]
def dl(q):
    for k in range(4):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('https://datalab.noirlab.edu/tap/sync',urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode(),timeout=60).read().decode())))
        except Exception as e: er=e; time.sleep(1)
    return [{'ERR':repr(er)[:120]}]
print(dl("select table_name from tap_schema.tables where table_name like 'desi%' or table_name like 'sdss_dr17.spec%' or table_name like 'vhs_dr5.vhs%' or table_name like 'sparc%'"))
print([x['column_name'] for x in dl("select column_name from tap_schema.columns where table_name='vhs_dr5.vhs_cat_v3'")][:60])
def at(r,ep): dt=2017.5-ep; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; return F(r,'ra')-dt*F(r,'pmra')/3.6e6/math.cos(math.radians(d)),d
def g(r):
    o={}
    a,d=at(r,2016); rad=1.2/3600
    o['desi']=dl(f"select targetid,mean_fiber_ra,mean_fiber_dec,spectype,subtype,z,survey,program,tsnr2_lrg from desi_dr1.zpix where 't'=q3c_radial_query(mean_fiber_ra,mean_fiber_dec,{at(r,2021)[0]},{at(r,2021)[1]},{2/3600})")
    o['sdss']=dl(f"select ra,dec,class,subclass,plate,mjd,fiberid from sdss_dr17.specobj where 't'=q3c_radial_query(ra,dec,{at(r,2005)[0]},{at(r,2005)[1]},{2/3600})")
    for n,c,ep in (('VHS','II/367/vhs_dr5',2012.5),('UKIDSS','II/319/las9',2008.5),('VIKING','II/343/viking2',2012),('UKgps','II/316/gps6',2007)):
        a,d=at(r,ep)
        try: o[n]=[x for v in viz(c,f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+"&-c.rs=1.5",2).values() for x in v]
        except Exception as e: o[n]=[{'ERR':'x'}]
    return o
with T(6) as ex:
    for r,o in zip(P,ex.map(g,P)): r['x']=o
json.dump(P,open('irg/f.json','w'))
ID={r['source_id'] for r in P}
for n,c in (('Kilic20','J/ApJ/898/84/table1'),('Kilic20p','J/ApJ/898/84/param'),('Caron','J/MNRAS/519/4529'),('McCleery','J/MNRAS/499/1890'),('OBrien24','J/MNRAS/527/8687'),('Jim23','J/MNRAS/518/5106'),('Berg19','J/ApJ/876/67')):
    try:
        t=viz(c,'',20000); h=[(k,{a:b for a,b in list(x.items()) if a in('ID','SpT','SpType','Type','Comp','Teff','WDJ','Name')}) for k,v in t.items() for x in v if any(str(b).split()[-1:] and str(b).split()[-1] in ID for b in x.values())]; print(n,{k:len(v) for k,v in t.items()},len(h),h[:20],flush=True)
    except Exception as e: print(n,'ERR',repr(e)[:80],flush=True)
for r in P:
    b=min(r['c'].values(),key=lambda c:c['er']); s=[]
    for n,ks in (('VHS',('Jap3','e_Jap3','Ksap3')),('VIKING',('Jap3','Jmag3')),('UKIDSS',('Yapermag3','Japermag3','Ymag','Jmag1','e_Jmag1')),('UKgps',('Jmag','Kmag'))):
        for z in r['x'][n][:1]: s.append((n,{k:z[k] for k in z if k in ks and z[k]} or list(z)[:0] or ('ERR' if 'ERR' in z else 'found')))
    print(r['source_id'],round(b['i'],2),s,'DESI',r['x']['desi'][:2],'SDSS',r['x']['sdss'][:1],flush=True)
