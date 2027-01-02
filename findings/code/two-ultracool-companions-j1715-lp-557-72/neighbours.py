import json,math,sys,subprocess; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
D=json.load(open('dsp/d.json')); W={r['source_id']:r for r in json.load(open('cwd/wd.json'))}; N=[i for i,v in D.items() if not v]; X=json.load(open('dsp/x.json'))
def g(i):
    r=W[i]; return aq(f"select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp,ruwe,visibility_periods_used from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{r['ra']},{r['dec']},{8/3600})) and source_id<>{i}")
with T(4) as ex: Q=dict(zip(N,ex.map(g,N)))
json.dump(Q,open('dsp/nb.json','w'))
for i in sorted(N,key=lambda i:F(W[i],'phot_g_mean_mag')):
    r=W[i]; s=subprocess.run(['git','-C','../skydex','grep','-l',i,'upstream/main'],capture_output=True,text=True).stdout.split(); m=subprocess.run(f'grep -l {i} mix/*.csv mix/*.json nbr/*.csv irf/*.csv',shell=True,capture_output=True,text=True).stdout.split()
    print(f"\n{i} G{F(r,'phot_g_mean_mag'):.1f} MG{r['MG']:.1f} plx {F(r,'parallax'):.2f}±{F(r,'parallax_error'):.2f} pm {F(r,'pmra'):.0f},{F(r,'pmdec'):.0f} ruwe {F(r,'ruwe'):.2f} vis {r['visibility_periods_used']} bprp {r['bp_rp']} dr3 {bool(r['g3'])}",[x.split('/')[-2:] for x in s],m)
    for x in sorted(Q[i],key=lambda x:F(x,'phot_g_mean_mag')):
        dx,dy=(F(x,'ra')-F(r,'ra'))*math.cos(math.radians(F(r,'dec')))*3600,(F(x,'dec')-F(r,'dec'))*3600
        print('    ',x['source_id'],f"sep {math.hypot(dx,dy):.2f} G{F(x,'phot_g_mean_mag'):.1f} plx {F(x,'parallax'):.2f}±{F(x,'parallax_error'):.2f} pm {F(x,'pmra'):.0f},{F(x,'pmdec'):.0f} bprp {x['bp_rp']} ruwe {x['ruwe']}", D.get(x['source_id']) or '')
