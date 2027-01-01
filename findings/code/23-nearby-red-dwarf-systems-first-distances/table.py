import json,csv,math,numpy as np
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
exec(open('nbr/g.py').read().split("X=json.load")[0].split("sys.path[:0]=['run']; from viz import viz")[1])
X=json.load(open('nbr/x.json')); K=json.load(open('nbr/keep.json')); D={r['source_id']:r for r in json.load(open('nbr/dr4.json'))}
out={'4254074298206166400':'likely L dwarf; held back until the Montreal list can be read','3122964286784239232':'likely L dwarf; held back until the Montreal list can be read','4147977542165727488':'likely L dwarf; held back until the Montreal list can be read','6664481000654460544':'in E. Roske public list','2840310942846430464':'in E. Roske public list','2850903362992518144':'Gaia DR2 parallax; in Sebastian et al. 2021','4103116196494982784':'no clean independent motion'}
import sys; sys.path[:0]=['lib']; from aip_tap import aq
cook={'2439605474976924032','3736186282650385024','2747608471811555968','4246502064693391872','1736763282765238912'}; rows=[]
for i in K:
    if i in out: continue
    r=X[i]['sys'][0]; Z=[dict(z) for z in aq(f"select source_id,ra,dec,phot_g_mean_mag,parallax,parallax_error,pmra,pmdec,ruwe,bp_rp from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{r['ra']},{r['dec']},0.0002))")]
    Z=sorted([z for z in Z if F(z,'parallax')>20],key=lambda z:F(z,'phot_g_mean_mag')); A=Z[0]; B=Z[1] if len(Z)>1 else None
    w=[1/F(z,'parallax_error')**2 for z in Z[:2]]; px=sum(a*F(z,'parallax') for a,z in zip(w,Z))/sum(w); spread=max(F(z,'parallax') for z in Z[:2])-min(F(z,'parallax') for z in Z[:2]) if B else 0
    d0=F(r,'dec')-17.5*F(r,'pmdec')/3.6e6; a0=F(r,'ra')-17.5*F(r,'pmra')/3.6e6/math.cos(math.radians(d0)); h=a0/15; hh=int(h); mi=int((h-hh)*60); D0=abs(d0); dm=int((D0-int(D0))*60); nm=f"J{hh:02d}{mi:02d}{'+' if d0>0 else '-'}{int(D0):02d}{dm:02d}"
    sep=math.hypot((F(A,'ra')-F(B,'ra'))*math.cos(math.radians(d0)),F(A,'dec')-F(B,'dec'))*3600 if B else np.nan
    c=X[i]['CatWISE']; c=c[0] if c else {}; t=X[i]['2MASS'][0]; J,Ks=F(t,'Jmag'),F(t,'Kmag'); mk=Ks+5*math.log10(px)-10+(.75 if B else 0)
    if i=='3378723232712833280': c={'pmRA':'','pmDE':''}
    pma=np.mean([F(z,'pmra') for z in Z[:2]]); pmd=np.mean([F(z,'pmdec') for z in Z[:2]])
    nf=lambda v,n=2:'' if v is None or not np.isfinite(v) else f'{v:.{n}f}'
    rows.append(dict(name=nm,gaia_dr4=A['source_id'],partner_gaia_dr4=B['source_id'] if B else '',ra_j2000=nf(a0,5),dec_j2000=nf(d0,5),parallax=nf(F(A,'parallax')),parallax_error=nf(F(A,'parallax_error')),partner_parallax=nf(F(B,'parallax')) if B else '',partner_parallax_error=nf(F(B,'parallax_error')) if B else '',distance_pc=nf(1000/px,1),G=nf(F(A,'phot_g_mean_mag')),partner_G=nf(F(B,'phot_g_mean_mag')) if B else '',bp_rp=nf(F(r,'bp_rp')),separation_arcsec=nf(sep),separation_au=nf(sep*1000/px,0),pmra_gaia=nf(pma,0),pmdec_gaia=nf(pmd,0),pmra_catwise=nf(F(c,'pmRA')*1000,0),pmdec_catwise=nf(F(c,'pmDE')*1000,0),J_2mass=nf(J),K_2mass=nf(Ks),M_K_each=nf(mk,1),twomass_offset_arcsec=t['_r'],ruwe=nf(F(A,'ruwe'),1),in_photometric_list='Cook et al. 2016' if i in cook else '',speed_across_sky_km_s=nf(4.74*math.hypot(pma,pmd)/px,0)))
rows.sort(key=lambda r:float(r['distance_pc'])); w=csv.DictWriter(open('nbr/neighbours.csv','w'),list(rows[0])); w.writeheader(); w.writerows(rows)
w=csv.writer(open('nbr/left_out.csv','w')); w.writerow(['gaia_dr4','reason']); [w.writerow([k,v]) for k,v in out.items()]
for r in rows: print(*[r[k] for k in('name','gaia_dr4','distance_pc','parallax','parallax_error','partner_parallax','partner_parallax_error','G','partner_G','separation_arcsec','separation_au','pmra_gaia','pmdec_gaia','pmra_catwise','pmdec_catwise','M_K_each','twomass_offset_arcsec','ruwe','speed_across_sky_km_s','in_photometric_list')],sep=' | ')
print(len(rows),sum(bool(r['partner_gaia_dr4']) for r in rows))
