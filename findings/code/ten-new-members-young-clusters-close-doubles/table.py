import json,csv,sys,numpy as np; sys.path[:0]=['lib','run','clu']; from aip_tap import aq; from viz import viz
exec(open('clu/multi.py').read().split('def run(nm)')[0])
drop={'5318113619285315840','5587583715724491264','5585493337961363072','5586866898561735808'}
Q=[s for s in json.load(open('clu/q15.json')) if s['id'] not in drop]; out=[]
LN=dict(ComaBer='Coma Berenices',IC2602='IC 2602',IC2391='IC 2391',NGC2451A='NGC 2451A')
def exp(cl,ra,dec):
    c=CL[cl]; R,e,n=b(c[0],c[1]); V=c[5]*R+4.74047/c[2]*(c[3]*e+c[4]*n); R,e,n=b(ra,dec); return e@V*c[2]/4.74047,n@V*c[2]/4.74047,4.74047/c[2]
for s in Q:
    Z=[dict(r) for r in aq(f"select {','.join(C)} from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{s['ra']},{s['dec']},0.0003))")]
    Z=sorted([z for z in Z],key=lambda z:F(z,'phot_g_mean_mag')); d0=s['dec']-1.5*s['pmdec']/3.6e6
    G=[dict(r) for r in aq(f"select source_id,phot_g_mean_mag,parallax,parallax_error,ruwe from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{s['ra']-1.5*s['pmra']/3.6e6/np.cos(np.radians(s['dec']))},{d0},0.0003))")]
    px,py,k=exp(s['cl'],s['ra'],s['dec']); W=[z for z in Z if np.isfinite(F(z,'parallax'))]
    A,B=W[0],(W[1] if len(W)>1 else None); f=[10**(-.4*F(z,'phot_g_mean_mag')) for z in W[:2]]
    mx=np.mean([F(z,'pmra') for z in W[:2]]); my=np.mean([F(z,'pmdec') for z in W[:2]]); mg=-2.5*np.log10(sum(f)); dv=k*np.hypot(mx-px,my-py); da=[k*np.hypot(F(z,'pmra')-px,F(z,'pmdec')-py) for z in W[:2]]
    sep=np.hypot((F(B,'ra')-F(A,'ra'))*np.cos(np.radians(s['dec'])),F(B,'dec')-F(A,'dec'))*3600 if B else np.nan
    try: xr=[v[0] for v in viz('J/A+A/682/A34/erass1-m',f"&-c={s['ra']:.5f}{s['dec']:+.5f}".replace('+','%2B')+"&-c.rs=12",3).values() if v]
    except Exception as e: xr='ERR'
    x='not covered' if s['cl']=='ComaBer' else 'ERR' if xr=='ERR' else xr[0]['IAUName']+' ('+xr[0]['_r']+' arcsec)' if xr else 'none'
    nf=lambda v,n=2:'' if v is None or not np.isfinite(v) else f'{v:.{n}f}'
    out.append(dict(cluster=LN[s['cl']],star_gaia_dr4=A['source_id'],partner_gaia_dr4=B['source_id'] if B else '',ra_deg=nf(F(A,'ra'),5),dec_deg=nf(F(A,'dec'),5),G=nf(F(A,'phot_g_mean_mag')),partner_G=nf(F(B,'phot_g_mean_mag')) if B else '',bp_rp=nf(F(A,'bp_rp')),partner_bp_rp=nf(F(B,'bp_rp')) if B else '',separation_arcsec=nf(sep),separation_au=nf(sep*1000/CL[s['cl']][2],0) if B else '',cluster_parallax=CL[s['cl']][2],parallax=nf(F(A,'parallax')),parallax_error=nf(F(A,'parallax_error')),partner_parallax=nf(F(B,'parallax')) if B else '',partner_parallax_error=nf(F(B,'parallax_error')) if B else '',pmra=nf(F(A,'pmra')),pmdec=nf(F(A,'pmdec')),partner_pmra=nf(F(B,'pmra')) if B else '',partner_pmdec=nf(F(B,'pmdec')) if B else '',cluster_pmra_here=nf(px),cluster_pmdec_here=nf(py),speed_off_km_s=nf(da[0]),partner_speed_off_km_s=nf(da[1]) if B else '',mean_speed_off_km_s=nf(dv),ruwe=nf(F(A,'ruwe'),1),deg_from_centre=nf(s['r'],1),dr3_at_position='; '.join(g['source_id']+(' parallax '+g['parallax'][:5]+' ruwe '+str(g['ruwe'])[:4] if g['parallax'] else ' no parallax') for g in G) or 'nothing',erosita=x))
w=csv.DictWriter(open('clu/members.csv','w'),list(out[0])); w.writeheader(); w.writerows(out)
for o in out: print(list(o.values()))
