import json,glob,numpy as np; from scipy.spatial import cKDTree
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
def load(g):
    S={}
    for p in glob.glob(g):
        for r in json.load(open(p)): S[r['source_id']]=r
    return list(S.values())
W=load('wd5/q/*.json'); D=list({r['source_id']:r for r in load('new4/q/*.json')+load('new4/w/*.json')+load('wd5/u/*.json')}.values()); H=load('byw/h/*.json')
pm=lambda r:np.hypot(F(r,'pmra'),F(r,'pmdec'))
def good(r,v=12): return F(r,'visibility_periods_used')>=v and F(r,'ruwe')<1.6 and F(r,'parallax_error')<1.5 and pm(r)>25 and F(r,'astrometric_excess_noise')<3
red=lambda r: F(r,'phot_g_mean_mag')-F(r,'phot_rp_mean_mag')>1.15 and F(r,'phot_g_mean_mag')+5*np.log10(F(r,'parallax'))-10>15
W=[r for r in W if not red(r) and good(r) and F(r,'phot_g_mean_mag')+5*np.log10(F(r,'parallax'))-10<17.5]; D=[r for r in D if F(r,'visibility_periods_used')>=12 and F(r,'ruwe')<1.8 and F(r,'parallax_error')<2]
ids={r['source_id'] for r in W}; D=[r for r in D if r['source_id'] not in ids]
print('WD-like clean',len(W),'ultracool',len(D),'hosts',len(H))
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
C=('ra','dec','pmra','pmdec','parallax','parallax_error','pmra_error','pmdec_error','phot_g_mean_mag')
def match(A,B,massA,shift,bright=False):
    a={k:np.array([F(r,k) for r in A]) for k in C}; b={k:np.array([F(r,k) for r in B]) for k in C}
    va=V(a['ra'],np.clip(a['dec']+shift,-89.99,89.99)); T=cKDTree(V(b['ra'],b['dec'])); out=[]
    nb=T.query_ball_point(va,np.radians(20000*a['parallax']/1000/3600)) 
    for i,js in enumerate(nb):
        for j in js:
            if A[i]['source_id']==B[j]['source_id']: continue
            if bright and b['phot_g_mean_mag'][j]>=a['phot_g_mean_mag'][i]: continue
            p,P=a['parallax'][i],b['parallax'][j]; X=P if b['parallax_error'][j]<a['parallax_error'][i] else p
            sep=np.degrees(2*np.arcsin(np.linalg.norm(va[i]-T.data[j])/2))*3600; au=sep*1000/X
            if au>20000 or sep<.5: continue
            e=np.hypot(a['parallax_error'][i],b['parallax_error'][j])*1.1; dp=abs(p-P)
            if (dp>3*e and dp>.03*X) or dp>4*e+.02*X: continue
            dv=4.74*np.hypot(a['pmra'][i]-b['pmra'][j],a['pmdec'][i]-b['pmdec'][j])/X
            ev=4.74*np.sqrt(a['pmra_error'][i]**2+a['pmdec_error'][i]**2+b['pmra_error'][j]**2+b['pmdec_error'][j]**2)/1.41/X
            mb=.08 if massA==.6 and not bright else np.interp(b['phot_g_mean_mag'][j]+5*np.log10(P)-10,[2,4,5,6,7.5,9,10.5,12,14,16],[1.6,1.1,.95,.8,.65,.5,.35,.2,.11,.08])
            if bright and B[j]['source_id'] in ids: mb=.6
            ve=42.1*np.sqrt((massA+mb)/au)
            if dv>ve+2*ev+(.3 if au<1000 else 0): continue
            out.append(dict(w=A[i],o=B[j],sep=sep,au=au,dv=dv,ev=ev,ve=ve))
    return out
bins=[0,500,1000,2000,5000,10000,20000]; h=lambda R:np.histogram([x['au'] for x in R],bins)[0]
Ra=match(W,D,.6,0); print('A real',h(Ra),'control',np.mean([h(match(W,D,.6,s)) for s in(1,-1,2,-2)],0))
json.dump(Ra,open('wd5/A2.json','w'))


for x in sorted(Ra,key=lambda x:x['au']): print(x['w']['source_id'],x['o']['source_id'],*[round(x[k],2) for k in('sep','au','dv','ev','ve')],'| WD MG %.1f bprp %s plx %.2f±%.2f | UCD G %.1f MG %.1f plx %.2f±%.2f'%(F(x['w'],'phot_g_mean_mag')+5*np.log10(F(x['w'],'parallax'))-10,x['w']['bp_rp'][:5],F(x['w'],'parallax'),F(x['w'],'parallax_error'),F(x['o'],'phot_g_mean_mag'),F(x['o'],'phot_g_mean_mag')+5*np.log10(F(x['w'],'parallax'))-10,F(x['o'],'parallax'),F(x['o'],'parallax_error')))
