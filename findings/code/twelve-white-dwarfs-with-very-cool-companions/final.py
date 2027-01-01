import json,csv,sys,re,numpy as np
src=open('wd5/age.py').read().split("rng=np")[0]; exec(src)
X={x['w']['source_id']:x for x in json.load(open('wd5/c17.json'))}
U=list(csv.DictReader(open('bd/ucs/main.csv'))); G=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None','null','NaN') else np.nan
p=np.array([[G(r,'sptnumabs_formula'),G(r,'G_Gaia'),G(r,'J_2MASS'),G(r,'plx_Gaia'),G(r,'plxerr_Gaia')] for r in U]); k=(p[:,3]>8)&(p[:,3]/p[:,4]>20)&(p[:,0]>=6)&(p[:,0]<20); S=p[k,0]; MGc=p[k,1]+5*np.log10(p[k,3])-10; MJc=p[k,2]+5*np.log10(p[k,3])-10
def typ(M,C,w): q=S[abs(C-M)<w]; return np.median(q),np.std(q),len(q)
ps=lambda c:(c+.012)/.881
# id: name, J (VHS, else 2MASS), source, g-r in SDSS system (source), list status
I={'2966488079752161280':('WDJ055024.35-194721.97',15.900,'2MASS',[19.0457-18.875,ps(19.0707-18.8664)],'not in EB21; common motion in Kervella 2022'),
'2706480895774745344':('WDJ223726.07+060414.16',16.394,'UKIDSS',[19.530-19.317,ps(19.5435-19.2590)],'not in any list checked'),
'3364779771707512064':('WDJ070142.94+183700.86',16.378,'2MASS',[ps(19.9650-19.6577)],'not in any list checked'),
'4527943918622124544':('WDJ181042.53+203246.74',16.340,'2MASS',[ps(17.6337-17.6433)],'not in any list checked'),
'6305318449331112320':('WDJ150233.84-174124.10',16.3228,'VHS',[ps(18.4141-18.2659)],'not in any list checked'),
'6102183160704340608':('WDJ144458.29-400802.63',16.0851,'VHS',[20.845-20.047],'not in any list checked'),
'2967036285081981312':('WDJ054016.12-195005.11',16.0762,'VHS',[ps(20.1575-19.7746)],'pair in EB21'),
'2083055736954942208':('WDJ202632.56+454933.16',15.887,'2MASS',[ps(19.4660-19.1313)],'pair in EB21 and Kervella 2022; partner is LSPM J2026+4549'),
'6531752007098105088':('WDJ233659.88-443840.34',16.1221,'VHS',[],'pair in EB21 and Kervella 2022'),
'2237151299446305408':('GD 544',15.308,'2MASS',[ps(15.3958-15.6319)],'pair in EB21, Kervella 2022 and WDS (KPP 3355)'),
'1372804382555189632':('WDJ154947.48+354432.38',16.589,'2MASS',[ps(19.3819-19.1328)],'pair in EB21'),
'6099223374187787904':('WDJ143222.15-445836.16',16.1527,'VHS',[20.182-19.630],'pair in EB21')}
O=[]
for i,(nm,J,js,gr,st) in I.items():
    x=X[i]; w,o=x['w'],x['o']; P,eP=(9.644,.020) if i=='2966488079752161280' else (F(w,'parallax'),F(w,'parallax_error')); MG=F(o,'phot_g_mean_mag')+5*np.log10(P)-10; MJ=J+5*np.log10(P)-10
    tg,sg,n=typ(MG,MGc,.3); tj,sj,_=typ(MJ,MJc,.25); cs=[(c,.03,'gr') for c in gr]+([] if x['sep']<2.5 else [(F(w,'bp_rp'),max(.015,.03*10**(.4*(F(w,'phot_g_mean_mag')-19.5))),'bprp')]); R=[]; rng=np.random.default_rng(1)
    for c,ec,kd in cs:
        for _ in range(40):
            try: R.append(fit(F(w,'phot_g_mean_mag')+5*np.log10(rng.normal(P,eP))-10,.03,rng.normal(c,ec),ec,kd)[:3])
            except Exception: pass
    R=np.array(R); q=np.percentile(R,[5,50,95],0); per=[np.median(R[j*40:(j+1)*40],0).round(2).tolist() for j in range(len(cs))]
    dp=F(o,'parallax')-P
    O.append(dict(white_dwarf=nm,wd_gaia_dr4=i,companion_gaia_dr4=o['source_id'],wd_ra_deg=round(F(w,'ra'),6),wd_dec_deg=round(F(w,'dec'),6),distance_pc=round(1000/P,1),separation_arcsec=round(x['sep'],2),separation_au=round(x['sep']*1000/P),wd_G=round(F(w,'phot_g_mean_mag'),2),companion_G=round(F(o,'phot_g_mean_mag'),2),companion_M_G=round(MG,2),companion_J=round(J,2),J_from=js,companion_M_J=round(MJ,2),type_from_M_G=round(tg-10,1) if tg>=10 else f'M{tg:.1f}',type_from_M_J=f'M{tj:.1f}' if tj<10 else f'L{tj-10:.1f}',wd_mass_low=round(q[0,0],2),wd_mass_mid=round(q[1,0],2),wd_mass_high=round(q[2,0],2),wd_teff_low=round(q[0,1],-1),wd_teff_mid=round(q[1,1],-1),wd_teff_high=round(q[2,1],-1),cooling_gyr_low=round(q[0,2],1),cooling_gyr_mid=round(q[1,2],1),cooling_gyr_high=round(q[2,2],1),wd_parallax=F(w,'parallax').__round__(2),wd_parallax_error=round(F(w,'parallax_error'),2),companion_parallax=round(F(o,'parallax'),2),companion_parallax_error=round(F(o,'parallax_error'),2),parallax_difference_sigma=round(abs(dp)/np.hypot(eP,F(o,'parallax_error')),1),wd_pmra=round(F(w,'pmra'),2),wd_pmdec=round(F(w,'pmdec'),2),companion_pmra=round(F(o,'pmra'),2),companion_pmdec=round(F(o,'pmdec'),2),speed_difference_km_s=round(x['dv'],2),speed_error_km_s=round(x['ev'],2),escape_speed_km_s=round(x['ve'],2),status=st))
    z=O[-1]; print(nm,z['distance_pc'],z['separation_arcsec'],z['separation_au'],'MG',z['companion_M_G'],'->%.1f±%.1f (%d)'%(tg,sg,n),'MJ',z['companion_M_J'],'->%.1f±%.1f'%(tj,sj),'| per colour',per,'| cool',z['cooling_gyr_low'],z['cooling_gyr_high'],'plxsig',z['parallax_difference_sigma'],'dv',z['speed_difference_km_s'],z['speed_error_km_s'],z['escape_speed_km_s'])
w=csv.DictWriter(open('wd5/companions.csv','w'),O[0]); w.writeheader(); w.writerows(O); print(k.sum())
