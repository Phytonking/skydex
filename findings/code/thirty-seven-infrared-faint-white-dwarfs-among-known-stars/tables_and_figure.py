import json,csv,math,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
SC=set(map(str,json.load(open('irg/scholz.json')))); E=json.load(open('irg/e.json')); P=[r for r in json.load(open('irg/f.json')) if r['source_id']!='3632534595649836160']
def nm(r):
    d=F(r,'dec')-17.5*F(r,'pmdec')/3.6e6; a=F(r,'ra')-17.5*F(r,'pmra')/3.6e6/math.cos(math.radians(d)); h=a/15; x=abs(d); return f"J{int(h):02d}{int(h%1*60):02d}{'+' if d>=0 else '-'}{int(x):02d}{int(x%1*60):02d}"
ids={r['source_id'] for r in P}; best=lambda r:r['c'][r['t']['k']]
o=csv.writer(open('irg/colours.csv','w')); o.writerow(['group','gaia_dr4','g_minus_r','r_minus_i','deficit','deficit_error','survey'])
n={}
for r in E+[]:
    if not r['t']: continue
    g='Picked here' if r['source_id'] in ids else 'Known infrared-faint (Bergeron et al. 2022)' if r['known'] else 'Other cold white dwarfs'
    c=best(r); n.setdefault(g,[]).append(r['t']['d']); o.writerow([g,r['source_id'],round(c['g']-c['r'],2),round(c['r']-c['i'],2),round(r['t']['d'],2),round(r['t']['e'],2),r['t']['k']])
for g,v in n.items(): print(g,len(v),'median D',round(np.median(v),2),'D<-.2:',sum(x<-.2 for x in v),'D>-.1',sum(x>-.1 for x in v))
P.sort(key=lambda r:-F(r,'parallax')); w=csv.writer(open('irg/stars.csv','w')); w.writerow('name,gaia_dr4,ra_2017.5,dec_2017.5,parallax_mas,parallax_error,distance_pc,pmra,pmdec,tangential_km_s,G,abs_G,g,r,i,z,survey,deficit,deficit_error,surveys_used,in_scholz_2022'.split(','))
rows=[]
for r in P:
    c=best(r); p=F(r,'parallax'); nz=sum(1 for c2 in r['c'].values() if all(c2[b]==c2[b] for b in 'gri')); S={'NSC':'DECam','PS1':'Pan-STARRS'}.get(r['t']['k'],r['t']['k'])
    L=[nm(r),r['source_id'],round(F(r,'ra'),6),round(F(r,'dec'),6),round(p,2),round(F(r,'parallax_error'),2),round(1000/p),round(F(r,'pmra')),round(F(r,'pmdec')),round(4.74*F(r,'pm')/p),round(F(r,'phot_g_mean_mag'),2),round(r['MG'],2),*[round(c[b],2) if c[b]==c[b] else '' for b in 'griz'],S,round(r['t']['d'],2),round(r['t']['e'],2),nz,'yes' if r['source_id'] in SC else 'no']; w.writerow(L); rows.append(L)
print(len(rows),'scholz',sum(L[-1]=='yes' for L in rows),'two+ surveys',sum(L[-2]>1 for L in rows),'dist',rows[0][6],rows[-1][6])
open('irg/table.md','w').write('| Name | Gaia DR4 number | Distance (pc) | Absolute G | g - r | r - i | Deficit | Scholz 2022 |\n| --- | --- | --- | --- | --- | --- | --- | --- |\n'+''.join(f"| {L[0]} | {L[1]} | {L[6]} | {L[11]} | {L[12]-L[13]:.2f} | {L[13]-L[14]:.2f} | {L[17]:.2f} ± {L[18]:.2f} | {L[20]} |\n" for L in rows))
# spectra against a plain glow (black body) matched to the blue half
S=[r for r in csv.DictReader(open('irg/spectra.csv')) if r['star'] in('J1515-0119','J2258+0128')]; csv.DictWriter(f:=open('irg/spectra_used.csv','w',newline=''),S[0].keys()).writeheader(); csv.DictWriter(f,S[0].keys()).writerows(S); f.close()
fig,ax=plt.subplots(2,1,figsize=(8,7),sharex=True)
for a,s in zip(ax,('J1515-0119','J2258+0128')):
    w_,f_,e_=[np.array([float(r[k]) for r in S if r['star']==s]) for k in('wavelength_a','flux_1e-17','error')]
    B=lambda l,T:(5500/l)**5*(math.exp(1.4388e8/5500/T)-1)/(np.exp(1.4388e8/l/T)-1); m=(w_<5300); bst=min(((lambda A:(np.sum(((f_[m]-A*B(w_[m],T))/e_[m])**2),T,A))(np.sum(f_[m]*B(w_[m],T)/e_[m]**2)/np.sum((B(w_[m],T)/e_[m])**2)) for T in range(3000,12000,25)))
    _,T,A=bst; q=lambda l:np.average(f_[abs(w_-l)<100],weights=e_[abs(w_-l)<100]**-2)
    print(s,'T',T,'chi2/n',round(bst[0]/m.sum(),2),'f/model at 7000,8000,9000',[round(q(l)/(A*B(l,T)),2) for l in(6000,7000,8000,9000)],'f(5500)/f(9500)',round(q(5500)/q(9500),1))
    a.plot(w_,A*B(w_,T),'--',color='#8a8a8a',lw=1.5,label='Plain glowing body matched to the blue half'); a.plot(w_,f_,color='#1c4e80',lw=1.2,label='DESI DR1 spectrum'); a.set_ylim(0); a.set_title(s,loc='left'); a.set_ylabel('Flux (10$^{-17}$ erg/s/cm$^2$/Å)'); a.spines[['top','right']].set_visible(False)
ax[0].legend(frameon=False); ax[1].set_xlabel('Wavelength (Å)'); plt.tight_layout(); plt.savefig('irg/two.webp',dpi=110); plt.savefig('irg/two.png',dpi=80)
