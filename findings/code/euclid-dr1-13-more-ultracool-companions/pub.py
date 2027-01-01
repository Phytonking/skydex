"""tables and picture for the 13 companions"""
import sys; sys.path[:0]=['bd','bd2']; from pick import *; import os,pickle,typ; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
o=sys.argv[1]; os.makedirs(o,exist_ok=True); H={}
for f in('bd2/hostA.csv','bd/host.csv'):
    for h in csv.DictReader(open(f)): H.setdefault(h['source_id'],h)
B={}
for r in pickle.load(open('bd2/spectra.pkl','rb')):
    F,E=typ.bn(r); n=np.isfinite(F).sum()
    if n>=40 and(r['name'] not in B or n>B[r['name']][2]): B[r['name']]=(F,E,n)
R.sort(key=lambda r:-r['type']); W=lambda f,D:(w:=csv.DictWriter(open(f'{o}/{f}','w'),D[0].keys()),w.writeheader(),w.writerows(D)); rows=[];mo=[];ep=[];sp=[]
bg='#0b1020'; fig,ax=plt.subplots(3,5,figsize=(20,10.5),facecolor=bg); ax=ax.ravel(); [q.axis('off') for q in ax[13:]]
for a,r in zip(ax,R):
    h=H[r['s']]; d=1000/r['plx']; p=r['pmf']; x=r['ex'] ; v=x.get('VHS') or {}; w=x.get('CatWISE') or {}; n='EUCL '+r['nm']; T=typ.nm(r['type']); g=lambda q,k,m=2:round(q[k],m) if isinstance(q,dict) and q.get(k) is not None and q[k]==q[k] else ''
    rows.append(dict(name=n,ra_deg=round(r['ra'],6),dec_deg=round(r['dec'],6),type=T,type_error=round(r['terr'],1),template_chi2=round(r['chi'],2),spectrum_snr=round(r['snr']),host_gaia_dr4=r['s'],host_G=round(r['G'],2),host_bp_rp=h['bp_rp'][:5],host_parallax_mas=round(r['plx'],3),distance_pc=round(d,1),separation_arcsec=round(r['sep'],1),projected_separation_au=round(r['au']),host_pmra=round(r['pm'][0],1),host_pmdec=round(r['pm'][1],1),pmra=round(p[0],1),pmdec=round(p[1],1),pm_error=round(p[2],1),sigma_from_standing_still=round(np.hypot(*p[:2])/p[2],1),sigma_from_host_motion=round(np.hypot(p[0]-r['pm'][0],p[1]-r['pm'][1])/p[2],1),VIS_AB=round(r['v'],2),Y_AB=round(r['y'],2),J_AB=round(r['j'],2),H_AB=round(r['h'],2),J_VHS=g(v,'Jap3'),Ks_VHS=g(v,'Ksap3'),W1=g(w,'W1mproPM'),W2=g(w,'W2mproPM'),brightness_minus_expected_mag=round(r['dM'],2)))
    for k,i in(('RA',0),('Dec',1)): mo.append(dict(name=n,axis=k,host_motion=round(r['pm'][i],1),companion_motion=round(p[i],1),error=round(p[2],1)))
    for q in r['P']: ep.append(dict(name=n,year=round(q[0],3),survey=q[4],dx_mas=round(q[1]),dy_mas=round(q[2]),error_mas=round(q[3])))
    F,E,_=B[r['oid']]; s=dict(F=F,E=E); z=typ.fit(s)[2][0]; q=typ.S[z[2]]; u=np.isfinite(F)&np.isfinite(q['F']); k=np.nansum(F[u]*q['F'][u])/np.nansum(q['F'][u]**2); m=np.nanmedian(F)
    a.set_facecolor(bg); a.tick_params(colors='#cbd5e1',labelsize=9); [t.set_color('#475569') for t in a.spines.values()]; a.set_xlim(1.2,1.87); a.set_ylim(-.2,3 if r['type']<20 else 5); a.axvspan(1.33,1.5,color='#1e3a5f',alpha=.5,lw=0)
    a.set_title(f"{r['nm'][:5]}{r['nm'][10:15]}   {T} ± {r['terr']:.1f}",color='white',fontsize=12); a.plot(typ.G/1e4,k*q['F']/m,color='#f59e0b',lw=1.6,label=f"known {typ.nm(z[1]).replace('.0','')} dwarf"); a.errorbar(typ.G/1e4,F/m,E/m,color='white',lw=1,elinewidth=.6); a.legend(fontsize=9,facecolor=bg,labelcolor='white',framealpha=.4)
    sp+=[dict(name=n,wavelength_micron=round(g_/1e4,4),flux=float(f'{f:.4g}'),error=float(f'{e:.3g}')) for g_,f,e in zip(typ.G,F,E) if f==f]
for a in ax[8:13]: a.set_xlabel('wavelength (micrometres)',color='#cbd5e1')
plt.tight_layout(); plt.savefig('bd2/spectra.png',dpi=80,facecolor=bg); W('companions.csv',rows);W('chart.csv',mo);W('positions.csv',ep);W('spectra.csv',sp)
for r in rows: print(*[r[k] for k in('name','type','type_error','distance_pc','separation_arcsec','projected_separation_au','host_gaia_dr4','pm_error','sigma_from_standing_still','sigma_from_host_motion','brightness_minus_expected_mag')],sep=' | ')
