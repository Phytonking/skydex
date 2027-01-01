import json,csv,numpy as np
S=json.load(open('bd/phot.json')); H={r['source_id']:r for r in csv.DictReader(open('bd/host.csv'))}; drop={'5082488822902853376':'known: Bravo 2025, arXiv 2612.17138','4741680694064424320':'known: arXiv 2612.17138','5063587878722505216':'known: Skydex cwise-j022920-321750','4877878406284069888':'in Gaia DR4 with parallax','4874327533482189824':'in Gaia DR4 with parallax'}
f=lambda x,k:float(x[k]) if x and x.get(k) not in(None,'') else np.nan
yr=lambda m:2000+(m-51544.5)/365.25; out=[]; VC=json.load(open('bd/vcal.json')); DT={k:float(np.mean(v)) for k,v in json.load(open('bd/dates.json')).items() if v}
# absolute 2MASS J vs spectral type (Dupuy & Liu 2012, rounded), M7..T6
ty=np.array([7,8,9,10,11,12,13,14,15,16,17,18]);jt=np.array([10.9,11.3,11.6,11.9,12.1,12.4,12.8,13.2,13.6,14.0,14.3,14.5]); w2t=np.array([9.4,9.7,10.0,10.2,10.4,10.6,10.9,11.1,11.4,11.6,11.8,12.1]); nm=lambda t:('M%d'%round(t) if round(t)<10 else 'L%d'%(round(t)-10) if round(t)<20 else 'T%d'%(round(t)-20))
for s in S:
    h=H[s['hosts'][0]]; c=np.cos(np.radians(s['dec'])); P=[(DT[s['hosts'][0]],0,0,30,'Euclid')]; n=s['nsc']; P.append((n['t'],-n['dx'],-n['dy'],max(n['e'],25),'NSC'))
    v=[x for x in s['vhs'] if f(x,'PriOrSec')>=0] if isinstance(s['vhs'],list) else []; v=min(v,key=lambda x:(not np.isfinite(f(x,'Jap3')),f(x,'_r'))) if v else None
    J=K=np.nan
    if v:
        m=[f(v,k) for k in('JMJD','KsMJD','HMJD') if np.isfinite(f(v,k))]; J,K=f(v,'Jap3'),f(v,'Ksap3')
        if m:
            o_=(VC.get(s['hosts'][0]) or dict(off=(0,0)))['off']; P.append((yr(np.mean(m)),(f(v,'RAJ2000')-s['ra'])*c*3.6e6-o_[0],(f(v,'DEJ2000')-s['dec'])*3.6e6-o_[1],70 if J<18 else 120,'VHS'))
    t2=s['2m'][0] if isinstance(s['2m'],list) and s['2m'] else None
    if t2: P.append((yr(f(t2,'JD')-2400000.5),(f(t2,'RAJ2000')-s['ra'])*c*3.6e6,(f(t2,'DEJ2000')-s['dec'])*3.6e6,1e3*max(f(t2,'errMaj'),.1),'2MASS'))
    w=s['cw'][0] if isinstance(s['cw'],list) and s['cw'] else None; W1,W2=f(w,'W1mproPM'),f(w,'W2mproPM')
    T=np.array([p[0] for p in P])-2016; e=np.array([p[3] for p in P]); A=np.c_[np.ones(len(T)),T]/e[:,None]; C=np.linalg.inv(A.T@A); fx=C@A.T@(np.array([p[1] for p in P])/e); fy=C@A.T@(np.array([p[2] for p in P])/e); se=np.sqrt(C[1,1]); hp=(float(h['pmra']),float(h['pmdec'])); d=5*np.log10(float(h['parallax']))-10
    # Euclid J(AB) to 2MASS-like J(Vega): empirical offset from those with VHS
    row=dict(hosts=s['hosts'],oid=s['oid'],ra=s['ra'],dec=s['dec'],status=drop.get(s['hosts'][0],'new'),hostG=f(h,'phot_g_mean_mag'),hostbr=f(h,'bp_rp'),plx=float(h['parallax']),sep=s['sep'],au=s['au'],pm=(fx[1],fy[1],se),hpm=hp,nsig0=float(np.hypot(fx[1],fy[1])/se),nsigc=float(np.hypot(fx[1]-hp[0],fy[1]-hp[1])/se),ep=[(round(p[0],1),p[4],round(p[1]),round(p[2]),round(p[3])) for p in P],VIS=s['v'],JE=s['j'],HE=s['h'],YE=s['y'],J=J,K=K,W1=W1,W2=W2,MJ=J+d,MW2=W2+d,MJE=s['MJ'])
    row['tJ']=float(np.interp(J+d,jt,ty)) if J==J else None; row['tW']=float(np.interp(W2+d,w2t,ty)) if W2==W2 else None; out.append(row)
json.dump(out,open('bd/final.json','w'))
o=[r['JE']-r['J'] for r in out if r['J']==r['J']]; print('J_E-J',np.round(o,2))
for r in sorted(out,key=lambda r:(r['status']!='new',-r['MJE'])): print(r['hosts'][0],r['status'][:22],f"G{r['hostG']:.1f} br{r['hostbr']:.1f} d{1000/r['plx']:.0f}pc sep{r['sep']:.1f} au{r['au']:.0f} J{r['J']:.2f} J-K{r['J']-r['K']:.2f} W1{r['W1']:.2f} W1-W2 {r['W1']-r['W2']:.2f} J-W2 {r['J']-r['W2']:.2f} MJ{r['MJ']:.1f} MW2 {r['MW2']:.1f} tJ {nm(r['tJ']) if r['tJ'] else None} tW {nm(r['tW']) if r['tW'] else None} | pm {r['pm'][0]:.0f} {r['pm'][1]:.0f} ±{r['pm'][2]:.0f} host {r['hpm'][0]:.0f} {r['hpm'][1]:.0f} | fixed {r['nsig0']:.0f}s comove {r['nsigc']:.1f}s",r['ep'][1:])
