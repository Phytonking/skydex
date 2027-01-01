import sys,pickle,csv,numpy as np; sys.path[:0]=['bd']; import typ
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SP=pickle.load(open('tdw/spectra.pkl','rb')); B='#0b1020'; o=sys.argv[1]
I=[('E53736191','J0334-5104',(-147.5,-97.2),2024.541,[(2012.585,-1710,-1106),(2013.87,-1615,-973),(2017.86,-1046,-624)],'LEHPM 3403'),('E23725368','J0134-5640',(110.9,-88.7),2024.934,[(2013.01,1345,-1107)],'Gaia DR4 4909954665159764352'),('E69018063','J0436-6404',(-7.0,-69.3),2024.464,[(2014.85,-99,-714),(2014.36,-83,-646)],'TYC 8884-705-1')]
fig,ax=plt.subplots(2,3,figsize=(16,8.5),facecolor=B); S=[]
for j,(e,n,pm,t0,P,h) in enumerate(I):
    for a in ax[:,j]: a.set_facecolor(B); a.tick_params(colors='#cbd5e1'); [q.set_color('#475569') for q in a.spines.values()]
    a=ax[0,j]; t=np.array([2011.5,2025.5])
    for i,(l,col) in enumerate((('east-west','#f59e0b'),('north-south','#38bdf8'))):
        a.plot(t,pm[i]*(t-t0)/1e3,color=col,lw=1.5,label=f'star, {l}'); a.errorbar([p[0] for p in P]+[t0],[-p[1+i]/1e3 for p in P]+[0],[.15 if n=='J0134-5640' else .1]*len(P)+[.03],fmt='o',color=col,mec='white',ms=7)
    a.axhline(0,color='#64748b',ls=':'); a.set_title(f'{n}: dots are the dwarf,\nlines are its star',color='white'); a.set_ylabel('shift (arcsec)',color='#cbd5e1'); a.legend(fontsize=9,facecolor=B,labelcolor='white')
    r=[r for r in SP if r['name']==e][0]; F,E=typ.bn(r); z=typ.fit(dict(F=F,E=E),e); q=typ.S[z[2][0][2]]; u=np.isfinite(F)&np.isfinite(q['F']); k=(F[u]*q['F'][u]/E[u]**2).sum()/(q['F'][u]**2/E[u]**2).sum(); m=np.nanpercentile(F,90); a=ax[1,j]
    a.plot(typ.G/1e4,k*q['F']/m,color='#f59e0b',lw=1.6,label=f"known {typ.nm(z[2][0][1]).replace('.0','')} dwarf"); a.errorbar(typ.G/1e4,F/m,E/m,color='white',lw=1,elinewidth=.5); a.set_ylim(-.4,1.9); a.axvspan(1.33,1.5,color='#1e3a5f',alpha=.5,lw=0); a.axvspan(1.6,1.8,color='#3b2f5f',alpha=.5,lw=0); a.set_xlabel('wavelength (micrometres)',color='#cbd5e1'); a.legend(fontsize=9,facecolor=B,labelcolor='white')
    S+=[dict(name=n,wavelength_micron=round(g/1e4,4),flux=float(f'{f:.4g}'),error=float(f'{s:.3g}')) for g,f,s in zip(typ.G,F,E) if f==f]
plt.tight_layout(); plt.savefig('tdw/fig.png',dpi=90,facecolor=B)
w=csv.DictWriter(open(o+'/spectra.csv','w'),S[0].keys()); w.writeheader(); w.writerows(S)
R=[]
for e,n,pm,t0,P,h in I:
    for i,ax_ in enumerate(('east-west','north-south')):
        for p in P: R.append(dict(name=n,direction=ax_,year=p[0],survey='VISTA' if p[0] in(2012.585,2013.01,2014.85) else 'DECam',expected_shift_arcsec=round(pm[i]*(t0-p[0])/1e3,3),measured_shift_arcsec=round(p[1+i]/1e3,3),error_arcsec=.15 if n=='J0134-5640' else .1))
w=csv.DictWriter(open(o+'/shifts.csv','w'),R[0].keys()); w.writeheader(); w.writerows(R)
