# Standard library only.
# census.csv: distinct Gaia source_ids of the entry's gravity_calibrators_census_1905.csv; flagged_in_entry = the id is in
#   its contaminated_calibrators_377.csv.
# solution_rows.csv: every Gaia DR4 row for those ids in the eight tables named in column 'table'.
# followup_rows.csv: names and catalogue matches (SIMBAD, WDS, SB9, the entry's BadCal column, NASA Exoplanet Archive).
import csv,math
rd=lambda p:list(csv.DictReader(open(p,encoding='utf-8')))
C=rd('census.csv');R=rd('solution_rows.csv')
census={r['gaia_dr4_source_id'] for r in C}
flagged={r['gaia_dr4_source_id'] for r in C if r['flagged_in_entry']=='1'}
vir='3740176925743994752'   # 70 Vir, removed by the entry's author
un=census-flagged-{vir}
print('census sources',len(census),'flagged',len(flagged&census),'unflagged (70 Vir left out)',len(un))
f=lambda x:float(x) if x else 0.0
def rows(t): return [r for r in R if r['table']==t and r['source_id'] in un]
ids=lambda t,cut=None:{r['source_id'] for r in rows(t) if cut is None or f(r['significance'])>=cut}
for t in ['NssTwoBodyOrbit','NssMultipleOrbits']: print('main table check',t,len(ids(t)))
print('main table check acceleration >=5',len(ids('NssAccelerationAstro',5)))
two=ids('NssTwoBodyOrbitSupp',5);mul=ids('NssMultipleOrbitsSupp',5);acc=ids('NssAccelerationAstroSupp',5)
for n,t in [('two-body supp','NssTwoBodyOrbitSupp'),('multiple supp','NssMultipleOrbitsSupp'),('acceleration supp','NssAccelerationAstroSupp')]:
    print(n,'any significance',len(ids(t)),'>=5',len(ids(t,5)))
final=[r for r in R if r['table'] in('NssTwoBodyOrbit','NssTwoBodyOrbitSupp') and r['solution_type'] in('Orbital','AstroSpectroSB1')]
def ok(a,b): return all(abs(f(a[k])-f(b[k]))<=3*math.hypot(f(a[k+'_error']),f(b[k+'_error'])) for k in('period','eccentricity'))
rv={r['source_id'] for r in rows('RvsTwoBodyOrbit') if any(r['source_id']==o['source_id'] and ok(r,o) for o in final)}
print('RVS orbits',len(ids('RvsTwoBodyOrbit')),'consistent with a final astrometric orbit',len(rv))
nls=ids('NssNonLinearSpectro');core=two|mul|acc|rv
print('UNION orbit or acceleration >=5 sigma:',len(core))
print('union with any orbit row (the entry rule) and acceleration >=5:',len(ids('NssTwoBodyOrbitSupp')|ids('NssMultipleOrbitsSupp')|acc))
print('velocity trends (NonLinearSpectro, no significance column)',len(nls),'not already in union',len(nls-core))
G={r['gaia_dr4_source_id']:f(r['phot_g_mean_mag']) for r in C}
print('union brighter than G=5.7:',sum(G[s]<5.7 for s in core))
tier={r['gaia_dr4_source_id']:r['contamination_tier'] for r in C}
print('union marked CANDIDATE_RUWE_IPD in the entry census:',sum(tier[s]=='CANDIDATE_RUWE_IPD' for s in core))
N={r['source_id']:r for r in rd('followup_rows.csv')}
print('WDS',sum(bool(N[s]['wds']) for s in core),'SB9',sum(N[s]['sb9']=='1' for s in core),'BadCal(entry column)',sum(N[s]['in_badcal_entry_column']=='1' for s in core),'known planet host',sum(N[s]['planet_host']=='1' for s in core))
def a0(r):
    if not r['a_thiele_innes']: return f(r['semi_major_axis'])
    A,B,Fa,Gt=(f(r[k+'_thiele_innes']) for k in 'abfg')
    u=(A*A+B*B+Fa*Fa+Gt*Gt)/2;v=A*Gt-B*Fa
    return math.sqrt(u+math.sqrt(max(u*u-v*v,0)))
best={}
for r in rows('NssTwoBodyOrbitSupp'):
    s=r['source_id']
    if s in two and f(r['significance'])>=5 and (s not in best or f(r['significance'])>f(best[s]['significance'])): best[s]=r
big=sorted(best,key=lambda s:-a0(best[s]))
print('two-body orbits >=5 sigma with photocentre axis >=1 mas:',sum(a0(best[s])>=1 for s in big))
print('name | G | a0 mas | P d | type | significance | linked science files')
for s in big[:12]: print(N[s]['name'],round(G[s],2),round(a0(best[s]),1),round(f(best[s]['period'])),best[s]['solution_type'],round(f(best[s]['significance']),1),N[s]['n_sci_files'])
print('largest accelerations (mas/yr^2):')
ac={r['source_id']:math.hypot(f(r['acceleration_ra']),f(r['acceleration_dec'])) for r in rows('NssAccelerationAstroSupp') if f(r['significance'])>=5}
for s in sorted(ac,key=lambda s:-ac[s])[:6]: print(N[s]['name'],round(G[s],2),round(ac[s],2),N[s]['n_sci_files'])
print('of the',len(two),'two-body sources, with an Orbital or AstroSpectroSB1 row at >=5:',len({r['source_id'] for r in rows('NssTwoBodyOrbitSupp') if r['source_id'] in two and r['solution_type'] in('Orbital','AstroSpectroSB1') and f(r['significance'])>=5}),
      '; only alternative or poorly-constrained rows:',len([s for s in two if all(r['solution_type'] not in('Orbital','AstroSpectroSB1') for r in rows('NssTwoBodyOrbitSupp') if r['source_id']==s)]))
