import json,csv,math
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
O=json.load(open('mix/a.json')); L=[]
W={'5296436025987000704':('J0908-6453','bare UCAC4 star'),'1183962474501861760':('J1509+1502','LAMOST M7 dwarf, no distance'),'2478731596250457216':('J0131-0631','GR* 96, with another motion'),'5839427163310209152':('J1319-7317','parallax of a background star'),'803881091693302784':('J1006+4126','LAMOST M6 dwarf, no distance'),'6288602093017673728':('J1347-2134','X-ray source only'),'6735206261492855040':('J1843-3509','background star only'),'5189981997375238784':('J0928-8610','2MASS star, no distance'),'148300620823307648':('J0442+2610','M4 dwarf, no distance'),'3220821783729309184':('J0536-0006','X-ray star, M4.5, no distance'),'2583147302097615872':('J0106+1053','X-ray source only'),'4542773822218920832':('J1731+1429','LAMOST M3 dwarf, no distance'),'3735968957305096064':('J1308+1052','LAMOST M7 dwarf, no distance'),'353027933566597376':('J0211+4545','bright star 4 arcsec away only')}
T=[]
for i,o in O.items():
    S=[z for z in o['dr4'] if F(z,'parallax')>20]; b=min(S,key=lambda z:F(z,'parallax_error')); S.sort(key=lambda z:F(z,'phot_g_mean_mag')); n,s=W[i]; d=1000/F(b,'parallax')
    sep='' if len(S)<2 else max(math.hypot((F(x,'ra')-F(y,'ra'))*math.cos(math.radians(F(x,'dec'))),F(x,'dec')-F(y,'dec'))*3600 for x in S for y in S)
    c=o['cw'][0] if o['cw'] else {}
    T.append((d,[n,b['source_id'],round(d,1),', '.join(f"{F(z,'parallax'):.2f} ± {F(z,'parallax_error'):.2f}" for z in S),', '.join(f"{F(z,'phot_g_mean_mag'):.2f}" for z in S),f'{sep:.2f}' if sep else 'not split',f"{F(b,'pmra'):.0f}, {F(b,'pmdec'):.0f}",f"{1000*F(c,'pmRA'):.0f}, {1000*F(c,'pmDE'):.0f}" if c else 'none',s]))
T.sort(); w=csv.writer(open('mix/fourteen.csv','w')); H=['Name','Gaia DR4 number','Distance (pc)','Parallax (mas)','G','Separation (arcsec)','Motion, Gaia (mas/yr)','Motion, CatWISE (mas/yr)','What SIMBAD has there']; w.writerow(H)
print('| '+' | '.join(H)+' |\n|'+' --- |'*len(H))
for _,t in T: w.writerow(t); print('| '+' | '.join(map(str,t))+' |')
