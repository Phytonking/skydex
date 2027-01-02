import sys,json,math,os,numpy as np; sys.path[:0]=['lib','hvy']; import aip
T=json.load(open('hvy/a.json')); G=T['G']; F=lambda x:float(x) if x not in(None,'','None') else float('nan')
TT=np.array([(3.0,1.3),(4.0,1.10),(4.6,1.0),(5.5,.88),(6.3,.78),(7.0,.70),(7.6,.64),(8.2,.58),(8.9,.50),(9.5,.43),(10.1,.36),(10.8,.28),(11.6,.20),(12.3,.16),(13.3,.12),(14.5,.10),(16,.08)]); mas=lambda g:float(np.interp(g,TT[:,0],TT[:,1]))
L=[]
for r in T['R']:
    a,b=G.get(str(r['source_id'])),G.get(str(r['source_id_secondary'])); p=F(r['parallax'])
    if not a or not b or not p>6.5 or F(r['separation'])<400: continue
    Ma,Mb=[F(x['phot_g_mean_mag'])+5*math.log10(p)-10 for x in(a,b)]; me=mas(Ma)+mas(Mb); K=F(r['separation'])**2/p**3/(4*math.pi**2)
    A=np.array([F(r['acceleration_ra_primary']),F(r['acceleration_dec_primary'])]); D=np.array([F(r['acceleration_ra_diff']),F(r['acceleration_dec_diff'])]); B=A+D
    ea=math.hypot(F(r['acceleration_ra_primary_error']),F(r['acceleration_dec_primary_error']))/2**.5; eb=math.hypot(ea,math.hypot(F(r['acceleration_ra_diff_error']),F(r['acceleration_dec_diff_error']))/2**.5)
    for k,v,e,s,M,Mo in(('a',A,ea,a,Ma,Mb),('b',B,eb,b,Mb,Ma)):
        n=np.hypot(*v)
        if n*K>2.2*max(mas(Mo),.1)+.3 and n/e>8: L.append(dict(id=str(s['source_id']),mate=str((b if k=='a' else a)['source_id']),k=k,p=p,M=M,m=mas(M),sep=F(r['separation']),acc=n,sig=n/e,need=n*K,have=mas(Mo),G=F(s['phot_g_mean_mag']),t=r['solution_type'][12:]))
L.sort(key=lambda o:-o['p']); json.dump(L,open('wob/a.json','w')); print(len(L),'stars')
ids=[i for o in L for i in(o['id'],o['mate'])]; ids=[i for i in dict.fromkeys(ids) if not any(os.path.exists(f'{d}/{i}_EPOCH_ASTROMETRY.csv') for d in('wgh/ep','hvy/ep','wob/ep'))]; print('need',len(ids),flush=True)
for k in range(0,len(ids),180):
    for t in range(3):
        try: f,m=aip.fetch(ids[k:k+180],'EPOCH_ASTROMETRY','wob/ep'); print(k,len(f),len(m),flush=True); break
        except Exception as e: print('err',str(e)[:100],flush=True)
