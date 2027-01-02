import csv,json,math
K={'J0012-0533':'G 158-39: WDS GIC 9002','J0926+1321':'Andrews et al. 2015; WDS SLN 17; Hartman & Lepine 2020','J2032-0848':'Hartman & Lepine 2020','J0159-0619':'LP 649-15: SIMBAD double','J1005+3328':'SIMBAD double','J0829+2539':'LP 367-160: SIMBAD names two components'}
L=list(csv.DictReader(open('dwd/pairs.csv')))
for r in L:
    if r['name'] in K: r['group']='known'; r['known_as']=K[r['name']]
    else: r['known_as']=''
L.sort(key=lambda r:({'firm':0,'probable':1,'known':2,'doubtful':3}[r['group']],float(r['distance_pc'])))
w=csv.DictWriter(fh:=open('dwd/final.csv','w'),list(L[0])); w.writeheader(); w.writerows(L); fh.close()
N=[r for r in L if r['group'] in('firm','probable')]; f=lambda k:[float(r[k]) for r in N if r[k]]
import collections; print(collections.Counter(r['group'] for r in L)); 
for k in('distance_pc','separation_arcsec','separation_au','abs_G_bright','abs_G_faint','motion_bright_mas_yr','motion_difference_km_s'): print(k,min(f(k)),max(f(k)))
for r in N: r['lowp']=min(float(r[k]) for k in('pseudocolour_bright','pseudocolour_faint'))
print('min pseudocolour sep>=.75',min(r['lowp'] for r in N if float(r['separation_arcsec'])>=.75),'close',[(r['name'],r['lowp']) for r in N if float(r['separation_arcsec'])<.75])
print('no DR3 parallax for at least one',sum(not(r['dr3_parallax_bright'] and r['dr3_parallax_faint']) for r in N),'resolved table',sum(r['in_gaia_resolved_pair_table']=='yes' for r in N),'sep>.75 n',sum(float(r['separation_arcsec'])>=.75 for r in N))
D={p['a']['source_id']:p for p in json.load(open('dwd/u.json'))}; good=lambda r:all(x==x and x/e>5 for x,e in D[r['brighter_gaia_dr4']]['p3']); print('both >5 sigma in DR3',sum(map(good,N)))
open('dwd/table.md','w').write('| Name | Group | Distance (pc) | Apart (arcsec) | Apart (au) | Absolute G | Gaia DR4, brighter star |\n| --- | --- | --- | --- | --- | --- | --- |\n'+''.join(f"| {r['name']} | {r['group']} | {float(r['distance_pc']):.0f} | {r['separation_arcsec']} | {r['separation_au']} | {float(r['abs_G_bright']):.1f} / {float(r['abs_G_faint']):.1f} | {r['brighter_gaia_dr4']} |\n" for r in N))
ok={(r['abs_G_bright'],r['pseudocolour_bright']) for r in N}|{(r['abs_G_faint'],r['pseudocolour_faint']) for r in N}
R=list(csv.reader(open('dwd/chart.csv'))); o=csv.writer(fh:=open('dwd/chart2.csv','w')); o.writerow(R[0])
for r in R[1:]:
    if r[0].startswith('Single'): o.writerow(r)
for r in N:
    if float(r['separation_arcsec'])>=.75:
        o.writerow(['Brighter star of a new pair',r['abs_G_bright'],r['pseudocolour_bright']]); o.writerow(['Fainter star of a new pair',r['abs_G_faint'],r['pseudocolour_faint']])
fh.close()
