import json,sys,numpy as np,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'t9'); import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS; from solve import P,pf,bary; from scipy.ndimage import map_coordinates
bg='#0b1020'; ra0,de0=61.1808,-64.3419; c=np.cos(np.radians(de0)); S=dict(ic6f07010='Hubble, Feb 2013',idl211010='Hubble, Aug 2018'); S['euc_NIR-J_102008209']='Euclid, Jun 2024'
sh={'ic6f07010':(-.28,.02),'idl211010':(.31,-.04),'euc_NIR-J_102008209':(0,0)}; fig=plt.figure(figsize=(15,9),facecolor=bg); gs=fig.add_gridspec(2,6,height_ratios=[1,1.15])
g=np.linspace(-3,4,280); X,Y=np.meshgrid(g,np.linspace(-2.5,4.5,280))
for k,(f,t) in enumerate(S.items()):
    h=fits.open(f't9/{f}.fits'); e=1 if h[0].data is None else 0; d=h[e].data.astype(float); w=WCS(h[e].header); px,py=w.all_world2pix(ra0+(X-sh[f][0])/3600/c,de0+(Y-sh[f][1])/3600,0); z=map_coordinates(np.nan_to_num(d),[py,px],order=1); a=fig.add_subplot(gs[0,2*k:2*k+2]); lo,hi=np.percentile(z,[20,99.3]); a.imshow(np.arcsinh((z-lo)/(hi-lo)*3),extent=(-3,4,-2.5,4.5),origin='lower',cmap='gray',vmin=0,vmax=1.9); p=[q for q in P if q['f']==f][0]; a.plot(p['x'],p['y'],'o',ms=26,mfc='none',mec='#22d3ee',mew=1.8); a.axvline(0,color='#f59e0b',lw=.8,ls=':'); a.axhline(0,color='#f59e0b',lw=.8,ls=':'); a.set_xlim(4,-3); a.set_title(t,color='white'); a.set_xticks([]); a.set_yticks([])
T=np.linspace(2012.7,2025,600); F=np.array([pf(t) for t in T]); E=[q for q in P if q['f'].startswith('euc')]; HS=[q for q in P if not q['f'].startswith('euc')]; pts=[(q['t'],q['x'],q['y'],.006,'Hubble') for q in HS]+[(E[0]['t'],np.mean([q['x'] for q in E]),np.mean([q['y'] for q in E]),.012,'Euclid')]
M=[];Yv=[]
off=np.array([[ (v-( (t-2018)*bary[j]+50.65*pf(t)[j])/1e3)/s**2 for j,v in enumerate((x,y))] for t,x,y,s,_ in pts]).sum(0)/sum(1/s**2 for *_,s,_ in pts)
for j,l in enumerate(('east','north')):
    a=fig.add_subplot(gs[1,3*j:3*j+3]); a.plot(T,off[j]+((T-2018)*bary[j]+50.65*F[:,j])/1e3,color='#f59e0b',lw=1.3,label='motion and distance of the star'); 
    for t,x,y,s,n in pts: a.errorbar(t,(x,y)[j],s,fmt='o',ms=7,color='#22d3ee' if n=='Hubble' else '#f472b6',mec='white')
    a.plot([],[],'o',color='#22d3ee',label='brown dwarf, Hubble'); a.plot([],[],'o',color='#f472b6',label='brown dwarf, Euclid'); a.set_facecolor(bg); a.legend(facecolor=bg,labelcolor='white'); a.set_title(f'Position, {l} (arcsec)',color='white'); a.tick_params(colors='#cbd5e1'); [q.set_color('#475569') for q in a.spines.values()]
plt.tight_layout(); plt.savefig('t9/fig.png',dpi=80,facecolor=bg)
import csv; w=csv.DictWriter(open('t9/positions.csv','w'),['year','telescope','direction','star_path_arcsec','dwarf_arcsec','error_arcsec']); w.writeheader()
for t,x,y,s,n in pts:
    for j,l in enumerate(('east','north')): w.writerow(dict(year=round(t,4),telescope=n,direction=l,star_path_arcsec=round(off[j]+((t-2018)*bary[j]+50.65*pf(t)[j])/1e3,4),dwarf_arcsec=round((x,y)[j],4),error_arcsec=s))
