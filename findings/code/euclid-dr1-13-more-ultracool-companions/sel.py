import json,sys,numpy as np; sys.path.insert(0,'bd')
R=json.load(open('bd2/cand.json')); N=json.load(open('bd2/nsc.json')); import os; DT=json.load(open('bd2/dates.json')) if os.path.exists('bd2/dates.json') else {}
out=[];und=[0,0];test=[0,0]
for r in R:
    L=N.get(r['oid']); 
    if not L: und[r['fk']]+=1; continue
    test[r['fk']]+=1; c=np.cos(np.radians(r['dec'])); t0=DT.get(r['oid'],2024.65); pm=np.array(r['pm']); best=None
    for o in L:
        t=2000+(float(o['mjd'])-51544.5)/365.25; dt=t0-t; q=np.array([(r['ra']-float(o['ra']))*c,r['dec']-float(o['dec'])])*3.6e6; e=np.hypot(30,1e3*float(o['raerr'] or .05)); ec=np.hypot(e,(0 if r['oid'] in DT else .35)*np.hypot(*pm)); fx=np.hypot(*q)/e; co=np.hypot(*(q-pm*dt))/ec
        b=dict(t=round(t,2),q=q.round().tolist(),exp=(pm*dt).round().tolist(),e=round(float(e)),fixed=float(fx),co=float(co),nd=int(o['ndet']),npm=[o['pmra'][:6],o['pmdec'][:6],o['pmraerr'][:4]])
        if best is None or co<best['co']: best=b
    r['nsc']=best
    if best['fixed']>4 and best['co']<3 and best['fixed']>2*best['co']: out.append(r)
print('tested',test,'no NSC',und); u=lambda k,st:len({r['oid'] for r in out if r['fk']==k and r['set']==st})
for st in 'AB': print(st,'movers real/fake',u(0,st),u(1,st))
K={r['oid'] for r in json.load(open('bd/final.json'))}
for r in sorted(out,key=lambda r:(r['fk'],r['set'],-np.hypot(*r['pm']))): b=r['nsc']; print('FAKE' if r['fk'] else 'real',r['set'],r['s'],f"G{r['G']:.1f} d{1000/r['plx']:.0f} pm{r['pm'][0]:.0f},{r['pm'][1]:.0f} sep{r['sep']:.1f} au{r['au']:.0f} V-J{r['v']-r['j']:.2f} MJ{r['MJ']:.1f} {r['ra']:.5f} {r['dec']:.5f} gaia{r['gid']} fixed{b['fixed']:.1f} co{b['co']:.1f} t{b['t']} n{b['nd']} npm{b['npm']}",'(first pass)' if r['oid'] in K else '')
json.dump(out,open('bd2/mov.json','w'))
