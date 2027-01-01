import json,numpy as np,urllib.request,io,sys; from PIL import Image; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
bg='#0b1020'; fig,ax=plt.subplots(1,2,figsize=(14,6),facecolor=bg); ax=ax[None]
S=dict(J073013=(112.57252,-64.83555))
for r,(n,(ha,hd)) in zip(ax,S.items()):
    o=json.load(open(f'byw/fit_{n}.json'))[0]; x=o['x']; c=np.cos(np.radians(x['dec'])); w=90; a=r[0]; ok=0
    for lay in('ls-dr10','ls-dr11-early','decaps2','des-dr2','unwise-neo7'):
        try:
            b=urllib.request.urlopen(f"https://www.legacysurvey.org/viewer/cutout.jpg?ra={x['ra']:.6f}&dec={x['dec']:.6f}&layer={lay}&pixscale={w/400}&size=400",timeout=90).read(); im=np.array(Image.open(io.BytesIO(b)).convert('RGB'))
            if im.std()>6: ok=lay; break
        except Exception as e: print(lay,e)
    print(n,ok); a.set_facecolor(bg)
    if ok: a.imshow(im,extent=(w/2,-w/2,-w/2,w/2))
    q=[e for e,k in o['E'] if k]; m=np.median([(e[1],e[2]) for e in q],0)/1000; a.plot(m[0],m[1],'o',ms=22,mfc='none',mec='#22d3ee',mew=2); hx,hy=(ha-x['ra'])*c*3600,(hd-x['dec'])*3600; a.plot(hx,hy,'s',ms=30,mfc='none',mec='#f59e0b',mew=2); a.set_title(f"J{n[1:5]}{'-6449' if n=='J073013' else '-4537'}: circle, the dwarf. Square, its star.",color='white'); a.set_xlim(w/2,-w/2); a.set_ylim(-w/2,w/2)
    a=r[1]; a.set_facecolor(bg); t=np.linspace(2011,2019.2,50)
    for j,(l,cl) in enumerate((('east','#f59e0b'),('north','#38bdf8'))):
        b=o['b'][j]; a.errorbar([e[0] for e in q],[e[1+j]/1e3-b[0]/1e3 for e in q],[e[3]/1e3 for e in q],fmt='o',color=cl,mec='white',ms=6); a.plot(t,(t-2015)*x['pmh'][j]/1e3,color=cl,lw=1.6,label=f'motion of the star, {l}')
    a.axhline(0,color='#64748b',ls=':'); a.legend(facecolor=bg,labelcolor='white'); a.set_ylabel('shift (arcsec)',color='#cbd5e1'); a.set_title('Dots: dated positions of the dwarf',color='white')
for a in ax.ravel(): a.tick_params(colors='#cbd5e1'); [s.set_color('#475569') for s in a.spines.values()]
plt.tight_layout(); plt.savefig('byw/fig.png',dpi=80,facecolor=bg)
