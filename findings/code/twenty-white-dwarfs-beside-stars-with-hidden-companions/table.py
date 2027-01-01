import json,csv,numpy as np
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
K=json.load(open('hid/k3.json')); N=json.load(open('hid/nss.json')); rows=[]
NM={'4994600705262107392':'HD 225201','3917663631751903360':'HD 100680','3781104420726094592':'HD 90843','3455047825220238848':'HD 39846','2806145440079914624':'BD+22 75','5651167334984483584':'HD 78674','4711710657086892416':'HD 10805','631415065014727552':'BD+17 2085','505560673434286336':'TYC 3692-956-1','280678659712925440':'TYC 3742-1881-1','757790114012202624':'TYC 2520-1119-1','5598404490695076864':'UCAC4 295-028232','3968203641499851776':'StKM 1-907','4721541420614492544':'UCAC3 55-5800','383851676901113216':'TYC 2790-1303-1','5166202618881201792':'UCAC2 27954407','5244339069119260416':'V625 Car'}
def tot(m,c):  # Cummings 2018 (MIST) initial-final masses; rough total life before the white dwarf
    mi=(m-.489)/.080 if m<.717 else (m-.184)/.187 if m<.867 else (m-.471)/.107
    return mi,c+(np.nan if mi<1 else 12*mi**-2.95+.0*mi)
for x in K:
    w,o=x['w'],x['o']; d=1000/F(o,'parallax'); i=o['source_id']
    orb=[z for t,z in N.get(i,[]) if t=='two_body_orbit']; ms=[z for t,z in N.get(i,[]) if t=='masses']
    b=max(orb,key=lambda z:float(z.get('significance',0))) if orb else {}
    # minimum mass from the mass row; true mass only where Gaia gives it
    m2=next((z['m2'] for z in ms if 'm2' in z),''); lo=min([z['m2_lower'] for z in ms if 'm2_lower' in z],default='')
    f=x.get('fit'); st=lambda v,n:'' if v in('',None) or not np.isfinite(float(v)) else f'{float(v):.{n}f}'
    ok=f and .45<f[1][0]<1.1 and f[1][3]<2
    rows.append(dict(star=NM.get(i,'Gaia DR3 '+(x.get('go') or {}).get('source_id',i)),star_gaia_dr4=i,white_dwarf=x['gf'],wd_gaia_dr4=w['source_id'],ra_deg=st(o['ra'],5),dec_deg=st(o['dec'],5),distance_pc=st(d,1),separation_arcsec=st(x['sep'],1),separation_au=st(x['sep']*d,0),star_G=st(o['phot_g_mean_mag'],2),star_parallax_dr3=st(x['p3'],2),star_parallax_dr3_error=st(x['p3e'],2),star_parallax_dr4=st(o['parallax'],2),star_parallax_dr4_error=st(o['parallax_error'],2),wd_parallax_dr4=st(w['parallax'],2),wd_parallax_dr4_error=st(w['parallax_error'],2),speed_difference_km_s=st(x['dv'],2),escape_speed_km_s=st(x['ve'],2),orbit_period_days=st(b.get('period',''),1),orbit_eccentricity=st(b.get('eccentricity',''),2),companion_mass=st(m2,2),companion_mass_lower=st(lo,2),gaia_tables=' '.join(x['nss']),wd_MG=st(x.get('MGw',''),2),wd_bp_rp=st(w['bp_rp'],2),wd_mass=st(f[1][0],2) if ok else '',wd_mass_low=st(f[0][0],2) if ok else '',wd_mass_high=st(f[2][0],2) if ok else '',cooling_gyr=st(f[1][2],1) if ok else '',cooling_gyr_low=st(f[0][2],1) if ok else '',cooling_gyr_high=st(f[2][2],1) if ok else '',earlier_pair_list='Hartman & Lepine 2020' if x['HL'] else 'Zenodo 24956918' if x['Badul'] else 'none found'))
    if ok and f[1][0]>.68: print(rows[-1]['star'],[(round(q[0],2),round(q[2],2),[round(float(v),2) for v in tot(q[0],q[2])]) for q in f])
rows.sort(key=lambda r:(not r['orbit_period_days'],float(r['distance_pc']))); json.dump(rows,open('hid/rows.json','w'))
w=csv.DictWriter(open('hid/companions.csv','w'),list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows: print('|',' | '.join([r['star'],r['distance_pc'],r['separation_arcsec'],r['star_parallax_dr3'] or 'none',r['star_parallax_dr4'],r['wd_parallax_dr4'],r['orbit_period_days'],r['orbit_eccentricity'],r['companion_mass'] or ('>'+r['companion_mass_lower']),r['wd_mass'],r['cooling_gyr'],r['earlier_pair_list'],r['gaia_tables']]),'|')
