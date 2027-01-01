import json,pickle,sys,numpy as np; sys.path.insert(0,'bd'); import typ
SP=pickle.load(open('bd2/spectra.pkl','rb')); mov=json.load(open('bd2/mov.json')); DT=json.load(open('bd2/dates.json'))
# 2MASS-system M_J against type (Dupuy & Liu 2012, rounded); Euclid J_AB - J = 1.1 as measured on the first 16 companions
ty=np.array([6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28]);mj=np.array([10.4,10.9,11.3,11.6,11.9,12.1,12.4,12.8,13.2,13.6,14.0,14.3,14.5,14.6,14.6,14.6,14.6,14.6,14.6,14.8,15.3,16.0,16.8])
B={}
for r in SP:
    F,E=typ.bn(r); n=np.isfinite(F).sum()
    if n<40: continue
    if r['name'] not in B or n>B[r['name']][2]: B[r['name']]=(F,E,n)
out=[]; seen=set()
for r in sorted(mov,key=lambda r:(r['fk'],r['set'],-np.hypot(*r['pm'])/r['sep'])):
    b=r['nsc']; z=None
    if r['oid'] in B:
        F,E,n=B[r['oid']]; z=typ.fit(dict(F=F,E=E)); sn=float(np.nanmedian(F/E))
    r['type']=None
    if z: r['type'],r['terr'],r['chi'],r['snr']=float(z[0]),float(max(z[1],1.4)),float(z[2][0][0]),sn; e=np.interp([r['type'],r['type']-r['terr'],r['type']+r['terr']],ty,mj); r['dM']=r['MJ']-1.1-e[0]; r['rng']=[float(r['MJ']-1.1-e[2]),float(r['MJ']-1.1-e[1])]
    out.append(r); print('FAKE' if r['fk'] else 'real',r['set'],r['s'],f"G{r['G']:.1f} d{1000/r['plx']:.0f} pm{np.hypot(*r['pm']):.0f} sep{r['sep']:.1f} au{r['au']:.0f} MJ{r['MJ']-1.1:.1f} fixed{b['fixed']:.0f} co{b['co']:.1f} n{b['nd']}",(f"{typ.nm(r['type'])}+-{r['terr']:.1f} chi{r['chi']:.1f} snr{r['snr']:.0f} dM{r['dM']:+.1f}" if z else 'NO SPECTRUM'))
json.dump(out,open('bd2/typed.json','w'),default=float)
