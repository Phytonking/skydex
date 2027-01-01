import json,math,numpy as np
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
N=json.load(open('cwd/g.json')); cnt={}
def fit(r):
    """motion from single DECam exposures; the only Gaia input is the position in 2017.5 (within 0.5 arcsec)"""
    cd=math.cos(math.radians(F(r,'dec'))); M=[]
    for m in r['meas']:
        t=2000+(F(m,'mjd')-51544.5)/365.25-2017.5; x=(F(m,'ra')-F(r,'ra'))*3600*cd; y=(F(m,'dec')-F(r,'dec'))*3600; e=max(.02,min(.15,math.hypot(F(m,'raerr'),F(m,'decerr'))/1.4))
        if F(m,'raerr')<.3: M.append((t,x,y,e))
    if len(M)<3: return None
    M=np.array(M); best=None
    for i in range(len(M)):
        for j in range(i):
            dt=M[i,0]-M[j,0]
            if abs(dt)<.9: continue
            v=(M[i,1:3]-M[j,1:3])/dt; p=M[i,1:3]-v*M[i,0]
            if np.hypot(*v)>1.3 or np.hypot(*p)>.5: continue
            q=np.hypot(*(M[:,1:3]-p-np.outer(M[:,0],v)).T)<.15; n=q.sum()
            if best is None or n>best[0]: best=(n,q)
    if best is None or best[0]<3: return None
    K=M[best[1]]; 
    if np.ptp(K[:,0])<.9: return None
    A=np.c_[np.ones(len(K)),K[:,0]]/K[:,3:4]; C=np.linalg.inv(A.T@A); px=C@A.T@(K[:,1]/K[:,3]); py=C@A.T@(K[:,2]/K[:,3])
    res=np.hypot(K[:,1]-px[0]-px[1]*K[:,0],K[:,2]-py[0]-py[1]*K[:,0]); s=max(1,np.sqrt(np.mean((res/K[:,3])**2)/2)); e=s*math.sqrt(C[1,1])
    return dict(n=len(K),n_all=len(M),span=float(np.ptp(K[:,0])),pmra=1000*px[1],pmdec=1000*py[1],e=1000*e,off=float(np.hypot(px[0],py[0])))
for r in N:
    f=fit(r); r['fit']=f; pm=F(r,'pm')
    if f: f['d']=math.hypot(f['pmra']-F(r,'pmra'),f['pmdec']-F(r,'pmdec')); f['static']=math.hypot(f['pmra'],f['pmdec'])/f['e']; r['ver']='yes' if f['d']<3*math.hypot(f['e'],3) +.05*pm and f['static']>5 else 'NO' if pm/f['e']>5 else 'weak'
    else: r['ver']='none'
    cnt[r['ver']]=cnt.get(r['ver'],0)+1
print(cnt); json.dump(N,open('cwd/h.json','w'))
for r in sorted(N,key=lambda r:-r['MG']):
    p=F(r,'parallax'); f=r['fit']; P=next((x for x in r['ps1'] if 'ERR' not in x),{})
    mags={}
    for m in r['meas']: mags.setdefault(m['filter'],[]).append((m))
    print(r['source_id'],f"{F(r,'ra'):.3f} {F(r,'dec'):+.3f} {1000/p:.0f}pc sn{p/F(r,'parallax_error'):.0f} G{F(r,'phot_g_mean_mag'):.1f} M{r['MG']:.2f} gr{r['grp']:.2f} pm{F(r,'pmra'):.0f},{F(r,'pmdec'):.0f} v{r['visibility_periods_used']}{' M' if r['mtl'] else ''} {r['ver']}",f"n{f['n']} {f['span']:.1f}yr {f['pmra']:.0f},{f['pmdec']:.0f}±{f['e']:.0f}" if f else '','PS1',[P.get(k,'')[:5] for k in('_r','gmag','rmag','imag','zmag','ymag')] if P else '','nsc',[(r['nsc'] or [{}])[0].get(k,'')[:5] for k in('gmag','rmag','imag','zmag')],r['sm'][:1])
