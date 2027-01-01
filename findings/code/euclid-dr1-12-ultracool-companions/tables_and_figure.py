import json,csv,os,sys,numpy as np; sys.path.insert(0,'bd'); import typ
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
K={'4769383649736601088','4942282368600187520','4867395662424587520'}
R=sorted([r for r in json.load(open('bd/final.json')) if r['status']=='new' and r['hosts'][0] not in K],key=lambda r:-r['MJE']); assert len(R)==12
T=json.load(open('bd/types.json')); pubt={'4747064422686164608':'T2','4800140043685468544':'T0'}
def nm(ra,dec):
    h=ra/15;H=int(h);M=int((h-H)*60);S=((h-H)*60-M)*60;a=abs(dec);D=int(a);m=int((a-D)*60);s=((a-D)*60-m)*60; return f"EUCL J{H:02d}{M:02d}{int(S*100)/100:05.2f}{'-' if dec<0 else '+'}{D:02d}{m:02d}{int(s*10)/10:04.1f}"
o='findings/code/euclid-dr1-12-ultracool-companions'; os.makedirs(o,exist_ok=True); rows=[];mo=[];ep=[]
x=lambda v,n=2:'' if v is None or v!=v else round(v,n)
for r in R:
    h=r['hosts'][0]; c=np.cos(np.radians(r['dec'])); t=T.get(h); st=pubt.get(h) or (typ.nm(t[0]) if t else '')
    rows.append(dict(name=nm(r['ra'],r['dec']),ra_deg=round(r['ra'],6),dec_deg=round(r['dec'],6),host_gaia_dr4=h,second_host_star=(r['hosts']+[''])[1],host_G=x(r['hostG']),host_bp_rp=x(r['hostbr']),host_parallax_mas=x(r['plx'],3),separation_arcsec=x(r['sep'],1),projected_separation_au=round(r['au']),host_pmra=x(r['hpm'][0],1),host_pmdec=x(r['hpm'][1],1),pmra=x(r['pm'][0],1),pmdec=x(r['pm'][1],1),pm_error=x(r['pm'][2],1),sigma_from_standing_still=x(r['nsig0'],1),sigma_from_host_motion=x(r['nsigc'],1),VIS_AB=x(r['VIS']),Y_AB=x(r['YE']),J_AB=x(r['JE']),H_AB=x(r['HE']),J_VHS_Vega=x(r['J']),Ks_VHS_Vega=x(r['K']),W1_Vega=x(r['W1']),W2_Vega=x(r['W2']),M_J_AB_at_host_distance=x(r['MJE'],1),type_from_spectrum=st,type_source='arXiv:2611.35138 (Euclid spectrum)' if h in pubt else ('this work (Euclid spectrum)' if t else 'no usable spectrum')))
    for ax,i in(('RA',0),('Dec',1)): mo.append(dict(name=rows[-1]['name'],axis=ax,host_motion=x(r['hpm'][i],1),companion_motion=x(r['pm'][i],1),error=x(r['pm'][2],1)))
    for e in r['ep']: ep.append(dict(name=rows[-1]['name'],year=e[0],survey=e[1],dx_mas=e[2],dy_mas=e[3],error_mas=e[4]))
for f,D in(('companions.csv',rows),('motions.csv',mo),('positions.csv',ep)):
    w=csv.DictWriter(open(f'{o}/{f}','w'),D[0].keys()); w.writeheader(); w.writerows(D)
sp=[]; Z={n:s for n,s in typ.S.items()}; fig,ax=plt.subplots(3,4,figsize=(16,10),facecolor='#0b1020')
for a,r,row in zip(ax.ravel(),R,rows):
    h=r['hosts'][0]; a.set_facecolor('#0b1020'); a.tick_params(colors='#cbd5e1',labelsize=9); [q.set_color('#475569') for q in a.spines.values()]
    s=Z.get(h); a.set_title(f"{row['name'][5:15]}{row['name'][15:20]}   "+(row['type_from_spectrum'] or 'flagged, no type'),color='white',fontsize=12); a.set_xlim(1.2,1.87); a.set_ylim(-.15,2.5); a.axvspan(1.33,1.5,color='#1e3a5f',alpha=.5,lw=0)
    if s is None or h not in T: a.text(1.53,1.2,'single exposure,\nall pixels flagged',color='#cbd5e1',ha='center'); continue
    n=np.nanmedian(s['F']); z=typ.fit(s)[2]; b=[q for q in z if not(h in pubt and q[0]<.05)][0]; q=typ.S[b[2]]; u=np.isfinite(s['F'])&np.isfinite(q['F']); k=np.nansum(s['F'][u]*q['F'][u])/np.nansum(q['F'][u]**2)
    a.plot(typ.G/1e4,k*q['F']/n,color='#f59e0b',lw=1.6,label=f"known {typ.nm(b[1]).replace('.0','')} dwarf"); a.errorbar(typ.G/1e4,s['F']/n,s['E']/n,color='white',lw=1,elinewidth=.6); a.legend(fontsize=9,facecolor='#0b1020',labelcolor='white',framealpha=.4)
    for g,f,e in zip(typ.G,s['F'],s['E']):
        if f==f: sp.append(dict(name=row['name'],wavelength_micron=round(g/1e4,4),flux=float(f'{f:.4g}'),error=float(f'{e:.3g}')))
w=csv.DictWriter(open(f'{o}/spectra.csv','w'),sp[0].keys()); w.writeheader(); w.writerows(sp)
for a in ax[-1]: a.set_xlabel('wavelength (micrometres)',color='#cbd5e1')
plt.tight_layout(); plt.savefig('bd/spectra.png',dpi=90,facecolor='#0b1020')
d=[dict(name=n,type=typ.nm(s['t']),type_found=typ.nm(z[0])) for n,s in typ.Tm if (z:=typ.fit(s,n))]; w=csv.DictWriter(open(f'{o}/typing_test.csv','w'),d[0].keys()); w.writeheader(); w.writerows(d)
for r in rows: print(r['name'],r['host_gaia_dr4'],r['type_from_spectrum'],r['separation_arcsec'],r['projected_separation_au'],r['sigma_from_standing_still'],r['sigma_from_host_motion'])
