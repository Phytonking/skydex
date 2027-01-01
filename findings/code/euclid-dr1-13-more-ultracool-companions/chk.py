import sys; sys.path.insert(0,'bd2'); from pick import *
import urllib.request,io,subprocess,re; from PIL import Image; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
rng=np.random.default_rng(1); H=[h for h in csv.DictReader(open('bd2/hostA.csv'))]; PM=np.array([(float(h['pmra']),float(h['pmdec'])) for h in H]); m=np.hypot(*PM.T)
tot=0
for r in R:
    p=np.array(r['pmf'][:2]); e=r['pmf'][2]; co=np.hypot(*(p-r['pm']))/e; fx=np.hypot(*p)/e; sel=PM[(m>.0)]; f=np.mean(np.hypot(*(sel-p).T)/e<3); tot+=f; print(r['nm'],r['s'],'pm %.0f'%np.hypot(*r['pm']),'co %.2f fixed %.1f chance %.4f'%(co,fx,f),len(r['P']),[q[4] for q in r['P']])
print('sum',tot)
fig,ax=plt.subplots(3,5,figsize=(20,12))
for a,r in zip(ax.ravel(),R):
    w=max(30,2.3*r['sep']); px=w/256
    try: im=Image.open(io.BytesIO(urllib.request.urlopen(f"https://www.legacysurvey.org/viewer/cutout.jpg?ra={r['ra']:.6f}&dec={r['dec']:.6f}&layer=ls-dr10&pixscale={px:.3f}&size=256",timeout=60).read())); a.imshow(im,extent=(w/2,-w/2,-w/2,w/2))
    except Exception as e: a.text(0,0,str(e)[:30])
    a.plot(0,0,'o',ms=18,mfc='none',mec='lime'); a.set_title(r['nm'][:11]+' sep %.1f'%r['sep'])
plt.tight_layout(); plt.savefig('bd2/cut.png',dpi=50)
import glob
for f in glob.glob('findings/**',recursive=True):
    if f.endswith(('.md','.csv','.json')):
        t=open(f,errors='replace').read()
        for r in R:
            k=r['nm'][1:7]+r['nm'][10:15] if 0 else r['nm'][:5]+r['nm'][5:7]
            if r['s'] in t or re.search(re.escape(r['nm'][:7])+r'[\d.]*'+re.escape(r['nm'][10:13]),t) or re.search(r'\b%s\d*'%re.escape('%.3f'%r['ra']),t) and re.search(re.escape('%.3f'%abs(r['dec'])),t): print('SKYDEX',r['nm'],f[36:])
