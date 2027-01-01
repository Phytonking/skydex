import json,sys,numpy as np; sys.path[:0]=['lib','run']; from aip_tap import aq; from viz import viz; from concurrent.futures import ThreadPoolExecutor as TP
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
L={x['d']['source_id']:x for x in json.load(open('new4/fl2.json'))}
W='5249745436530013824 571831365971285504 210417667671898368 4704688557356773376 3402171177165530112 6132113619559897472 492483631882723712 3115658238179076736 3725933027484694656 4937961631499369344 5242654926536220032 3623437275096400640 5843480856514531072 3749191920364231168 5383323794198148224 3071028889407882368 443758121263380864 5640849316010322432 5443893385806317440 581485730896673408'.split()
def one(i):
    h=L[i]['h']; d=F(h,'dec'); a=F(h,'ra')-17.5*F(h,'pmra')/3.6e6/np.cos(np.radians(d)); d-=17.5*F(h,'pmdec')/3.6e6; o=[]
    for c,rs in(('B/wds/wds',60),('J/ApJS/235/6/catalog',40),('J/A+A/657/A7/tablea3',40),('J/A+A/657/A7/tablea2',40),('J/AJ/164/3',20),('J/AJ/167/253',60),('J/AJ/162/192',20),('J/AJ/159/19',20),('J/A+A/669/A139',30)):
        try:
            for t,v in viz(c,f'&-c={a}+{d}&-c.rs={rs}&-out.add=_r',30).items():
                for r in v:
                    if 'A7' in c and r.get('EDR3-Source')==r.get('EDR3-Parent'): continue
                    o.append('   '+t+' '+str({k:z for k,z in r.items() if z and k in('_r','WDS','Disc','Comp','sep2','mag1','mag2','ID','m_ID','Sep','Vmag','EDR3-Source','EDR3-Parent','Gmag','Plx','TOI','TIC','Name','SpType','rho','Dmag')}))
        except Exception as e: o.append('   '+c+' ERR')
    return i,o
with TP(5) as ex:
    for i,o in ex.map(one,W): print(i,len(o)); [print(z) for z in o]
for r in aq("select * from gaiadr4.gaia_source where source_id in (3402171177165529984,3402171177165530112,3402171172872387456)"): print({k:str(r[k])[:11] for k in('source_id','ra','dec','parallax','parallax_error','pmra','pmdec','phot_g_mean_mag','phot_rp_mean_mag','ruwe','ipd_frac_multi_peak','visibility_periods_used')})
