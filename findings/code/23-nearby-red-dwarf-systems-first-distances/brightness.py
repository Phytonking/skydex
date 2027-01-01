import json,math,sys,numpy as np; sys.path[:0]=['run']; from viz import viz
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
R=[r for r in json.load(open('nbr/dr4.json')) if F(r,'visibility_periods_used')>=15 and F(r,'parallax_error')<.1 and F(r,'ruwe')<1.3 and math.hypot(F(r,'pmra'),F(r,'pmdec'))>40 and np.isfinite(F(r,'bp_rp'))]
c=np.array([F(r,'bp_rp') for r in R]); M=np.array([F(r,'phot_g_mean_mag')+5*math.log10(F(r,'parallax'))-10 for r in R]); ms=M<9.7+3.3*c
def seq(x): 
    z=M[ms&(abs(c-x)<.08)]; return (np.median(z),np.percentile(z,16),np.percentile(z,84)) if len(z)>8 else None
X=json.load(open('nbr/x.json')); out=[]
for i,x in sorted(X.items(),key=lambda t:-F(t[1]['sys'][0],'parallax')):
    print()
    for r in x['sys']:
        p=F(r,'parallax'); mg=F(r,'phot_g_mean_mag')+5*math.log10(p)-10; s=seq(F(r,'bp_rp')); d=mg-s[0] if s else np.nan
        print(r['source_id'],f"{F(r,'ra'):.4f} {F(r,'dec'):+.4f} {1000/p:.1f}pc plx{p:.2f}±{F(r,'parallax_error'):.2f} G{F(r,'phot_g_mean_mag'):.1f} MG{mg:.1f} c{F(r,'bp_rp'):.2f} off-seq {d:+.2f} pm {F(r,'pmra'):.0f},{F(r,'pmdec'):.0f} ru{F(r,'ruwe'):.1f} v{r['visibility_periods_used']}")
    f=lambda n,ks:[tuple(z.get(k) for k in ks) for z in x[n][:3]]
    print('   2M',f('2MASS',('_r','Jmag','Hmag','Kmag','Qflg')),'AW',f('AllWISE',('_r','W1mag','W2mag')),'CW',f('CatWISE',('pmRA','e_pmRA','pmDE','e_pmDE')),'DR2',f('DR2',('_r','Plx','e_Plx','Gmag','pmRA','pmDE')),'UPM',f('UPM',('pmRA','pmDE')),'VVV',x['VVVpm'][:1])
for n,c0,a,d in(('LSPM','I/298/lspm_n',252.1933,10.6475),('CNS5','J/A+A/670/A19/cns5',269.452,4.694),('GCNS1','J/A+A/649/A6/table1c',217.3934,-62.676),('GCNSrej','J/A+A/649/A6/table1r',None,None),('LSPM2','I/298/lspm_n',206.109,51.689)):
    try: print(n,{k:(len(v),list(v[0].items())[:4]) for k,v in (viz(c0,f"&-c={a:.4f}{d:+.4f}".replace('+','%2B')+"&-c.rs=30",3) if a else viz(c0,'',2)).items()})
    except Exception as e: print(n,repr(e)[:80])
