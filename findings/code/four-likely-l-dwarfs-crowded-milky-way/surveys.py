import json,sys,math; sys.path[:0]=['lib','run']; from viz import viz; from aip_tap import aq
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
L=['4147977542165727488','4254074298206166400','3122964286784239232','4261497479196695424','6673363199175999360','2625936102763103872','5887283338258173056','4107935836991483648','4106502314304520320']
R=[dict(r) for r in aq("select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,phot_rp_mean_mag,bp_rp,ruwe,visibility_periods_used from gaiadr4.gaia_source where source_id in ("+','.join(L)+")")]
out={}
for r in R:
    i=r['source_id']; p=F(r,'parallax'); print('\n',i,f"{F(r,'ra'):.5f} {F(r,'dec'):+.5f} {1000/p:.1f}pc±{F(r,'parallax_error'):.2f}mas G{F(r,'phot_g_mean_mag'):.2f} G-RP{F(r,'phot_g_mean_mag')-F(r,'phot_rp_mean_mag'):.2f} pm {F(r,'pmra'):.0f},{F(r,'pmdec'):.0f} ru{F(r,'ruwe'):.2f}",flush=True)
    out[i]={'r':r}
    for n,c,ep,rs in (('UKIDSSgps','II/316/gps6',2007.5,1.5),('UKIDSSlas','II/319/las9',2008,1.5),('VVV','II/376/vvv4',2012,1),('VIRAC','J/MNRAS/474/1826',2012,1.5),('VHS','II/367/vhs_dr5',2012,1.2),('CatWISE','II/365/catwise',2014,2.5),('2MASS','II/246/out',2000,2),('PS1','II/349/ps1',2012,1.2),('DECaPS','II/377/decaps2',2017,1),('AllWISE','II/328/allwise',2010.5,2)):
        dt=2017.5-ep; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; a=F(r,'ra')-dt*F(r,'pmra')/3.6e6/math.cos(math.radians(d))
        try: v=[x for q in viz(c,f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+f"&-c.rs={rs}",4).values() for x in q]
        except Exception as e: v=[{'ERR':repr(e)[:50]}]
        out[i][n]=v
        for x in v[:2]: print('  ',n,{k:str(s)[:9] for k,s in x.items() if k in('_r','ERR','Jmag','Hmag','Kmag','Ksmag','Jmag1','Hmag1','K1mag','K1mag1','Ksmag3','Jmag3','Hmag3','Jpmag','Jap3','Hap3','Ksap3','Kspmag','pmRA','pmDE','e_pmRA','e_pmDE','Epoch','gmag','rmag','imag','zmag','ymag','W1mag','W2mag','Qflg')},flush=True)
json.dump(out,open('hpm/l.json','w'))
