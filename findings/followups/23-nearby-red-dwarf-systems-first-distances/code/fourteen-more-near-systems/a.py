import json,sys,math; sys.path[:0]=['lib','run']; from viz import viz; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
I='5296436025987000704 1183962474501861760 2478731596250457216 5839427163310209152 803881091693302784 6288602093017673728 6735206261492855040 5189981997375238784 148300620823307648 3220821783729309184 2583147302097615872 4542773822218920832 3735968957305096064 353027933566597376'.split()
R={r['source_id']:r for r in json.load(open('irf/near.json'))['row'].values()}
c='source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp,ruwe,visibility_periods_used,radial_velocity'
def f(i):
    r=R[i]; cd=math.cos(math.radians(F(r,'dec'))); o={'row':r}
    for k in range(4):
        try: o['dr4']=[dict(z) for z in aq(f"select {c} from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{r['ra']},{r['dec']},0.0012))")]; break
        except Exception as e: pass
    for n,cat,ep,rs in (('cw','II/365/catwise',2014,2.5),('tm','II/246/out',2000,3)):
        dt=2017.5-ep; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; a=F(r,'ra')-dt*F(r,'pmra')/3.6e6/cd
        try: o[n]=[x for q in viz(cat,f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+f"&-c.rs={rs}",2).values() for x in q]
        except Exception: o[n]='ERR'
    return i,o
O=dict(T(4).map(f,I)); json.dump(O,open('mix/a.json','w'))
for i,o in O.items():
    r=o['row']; print('\n',i,f"{F(r,'ra'):.4f} {F(r,'dec'):+.4f} pm {F(r,'pmra'):.0f},{F(r,'pmdec'):.0f}")
    for z in o['dr4']: print('   DR4',z['source_id'],round(math.hypot((F(z,'ra')-F(r,'ra'))*math.cos(math.radians(F(r,'dec'))),F(z,'dec')-F(r,'dec'))*3600,2),'plx',z['parallax'][:6] if z['parallax'] else None,z['parallax_error'],'pm',z['pmra'][:6] if z['pmra'] else None,z['pmdec'][:6] if z['pmdec'] else None,'G',z['phot_g_mean_mag'][:5],'c',z['bp_rp'],'ru',z['ruwe'],'v',z['visibility_periods_used'])
    print('   CW',[(x['pmRA'],x['pmDE'],x['e_pmRA']) for x in o['cw']] if o['cw']!='ERR' else 'ERR','2M',[(x['_r'],x['Jmag'],x['Kmag']) for x in o['tm']] if o['tm']!='ERR' else 'ERR')
