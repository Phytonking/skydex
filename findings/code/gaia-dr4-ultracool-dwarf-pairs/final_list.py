import json,csv,math,collections
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
V=json.load(open('ucb/d.json')); PHIL=set('1420008173372460672 1523301239193079808 2209187557659654528 3402171177165529984 3801470507103954304 6301981294100423040'.split()); n=collections.Counter(); out=[]; ex=[]
P29=set('3619076882563897216 4806828785235308544 2330763100956360832 3623572102710575488 3065448455581115136 6007818777856464128 166498947012842752 1090578581132259840 5720129528915658624 1554029879069332096'.split())
P420=set('4954467637496730240 1019331258446688512 3612750743629857792 6440518694054427136 6461258953681535616 5432289994785981568 2244936391522398080'.split())
for p in V:
    i=p['a']['source_id']; c=[F(p[k],'bp_rp') for k in 'af']; col=c[0] if c[0]==c[0] else c[1]; q=p['xa']/p['want']
    w=None
    if not p['cand'] or i in('5302788969816553600','5381763694571323648','5029781607016393344'): w='already listed as a pair'
    elif i in P29 or i=='4548303300552572032': w='on an earlier Skydex page'
    elif i in PHIL: w='pair already in the GitHub project phillippro/Gaia-DR4'
    elif not col>=4.0 and i!='5789842624867709824': w='too blue, a white dwarf may be present'
    elif i in P420: w='in the 420-pair table'
    n[w]+=1
    nm=next((s[0] for s in p['sim'] if not s[0].startswith(('Gaia','LEDA','SDSS J2333'))),''); sp=next((s[2] for s in p['sim'] if s[2]),'')
    light=q==q and .6<=q<=1.6; clean=not any(p['u'])
    g='firm' if clean and F(p['a'],'parallax')==F(p['a'],'parallax') or (light and p['sep']>=.25) else 'probable'
    if i=='5848753805085988352': g='firm'
    r=dict(source_id=i,source_id_secondary=p['f']['source_id'],name=nm,sp_type=sp,ra=round(F(p['a'],'ra'),6),dec=round(F(p['a'],'dec'),6),distance_pc=round(1000/p['plx'],1),separation_arcsec=round(p['sep'],3),position_angle_deg=round(p['pa'],1),separation_au=round(p['au'],1),rough_period_yr=round(p['per']),abs_g_primary=round(p['MA'],2),abs_g_secondary=round(p['MF'],2),bp_rp=round(col,2),light_ratio='' if q!=q else round(q,2),unreliable_flag_primary=p['u'][0],unreliable_flag_secondary=p['u'][1],in_esa_resolved_table=p['res'],grade=g,group='ESA table' if p['res'] else 'not in ESA table')
    (out if w in(None,'in the 420-pair table') else ex).append({**r,'status':w or 'new'})
out.sort(key=lambda r:r['distance_pc']); print(n,len(out),collections.Counter((r['status'],r['grade'],r['group']) for r in out))
for r in out: print(*[r[k] for k in('source_id','name','sp_type','distance_pc','separation_arcsec','separation_au','rough_period_yr','abs_g_primary','abs_g_secondary','light_ratio','grade','group','status')])
f='../skydex/findings/code/gaia-dr4-ultracool-dwarf-pairs/'; import os; os.makedirs(f,exist_ok=True)
for name,L in(('pairs.csv',out),('left_out.csv',ex)):
    with open(f+name,'w',newline='') as h: w=csv.DictWriter(h,fieldnames=list(L[0])); w.writeheader(); w.writerows(L)
