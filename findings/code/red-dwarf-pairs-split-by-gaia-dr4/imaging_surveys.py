import json,math,csv,re,collections,numpy as np
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
P=json.load(open('rdp/f.json')); n=collections.Counter(start=len(P))
# Robo-AO (Lamman+ 2020, table 5: NAO = companions seen), DR2 ids and positions
L=[]; h=None
for l in open('refs/wds/J_AJ_159_139.tsv'):
    if l.startswith('#Table'): h=None
    if l.startswith('#') or not l.strip(): continue
    t=l.rstrip('\n').split('\t')
    if h is None: h=t; continue
    if t[0].startswith('-') or not re.match(r'\s*[\d.]+\s*$',t[0]): continue
    L.append(dict(zip(h,[x.strip() for x in t])))
T5=[r for r in L if 'NAO' in r]; print('Lamman rows',len(L),'table5',len(T5),collections.Counter(r['NAO'] for r in T5),[k for k in L[-1]][:20])
pos=[(float(r['_RAJ2000']),float(r['_DEJ2000'])) if '_RAJ2000' in r else None for r in L]
ao=[q for q,r in zip(pos,L) if q and ('NAO' not in r or r['NAO'] not in('','0'))]; obs=[q for q,r in zip(pos,L) if q and 'NAO' in r and r['Obs'] not in('','N','n','0')]; print('obs',len(obs),'with comp',len(ao),collections.Counter(r.get('Obs') for r in T5).most_common(4))
W=[]
for l in open('refs/wds/J_AJ_157_216.tsv'):
    t=l.split('\t')
    if len(t)>5 and re.match(r'^\s*[\d.]+$',t[0]): W.append((float(t[0]),float(t[1])))
pk=set(re.findall(r'\b\d{15,19}\b',''.join(open(f'rdp/lit/2604.22983/table{i}.txt').read() for i in(4,5,6))))
def near(Q,a,d,r=8): return any(abs(q[1]-d)<r/3600 and math.hypot((q[0]-a)*math.cos(math.radians(d)),q[1]-d)*3600<r for q in Q)
K=[]
for p in P:
    a=p['a']; dt=17.5; d=F(a,'dec')-dt*F(a,'pmdec')/3.6e6; r=F(a,'ra')-dt*F(a,'pmra')/3.6e6/math.cos(math.radians(d)); p['j']=(r,d); dist=1000/p['plx']
    if p['sep']>=1.5: n['wider than 1.5']+=1; continue
    if any(s[1] in('**','EB*','SB*') for s in p['sim']): n['SIMBAD double']+=1; continue
    if near(ao,r,d): n['Robo-AO']+=1; continue
    if near(W,r,d,15) or {str(x) for x in p['d3']}&pk or p['a']['source_id'] in pk: n['Winters/POKEMON']+=1; continue
    if dist<25: n['<25pc']+=1; print('near',a['source_id'],p['f']['source_id'],round(dist,1),round(p['sep'],2),p['sim'],p['p3'],round(p['xa']/p['want'],2)); continue
    q=p['xa']/p['want']; p['q']=q; ru=max(F(p['a'],'ruwe'),F(p['f'],'ruwe'))
    p['g']='confirmed' if .6<q<1.5 and p['xa']>.02 else 'not confirmed'; p['robs']=near(obs,r,d); K.append(p)
n['kept']=len(K); print(n); C=[p for p in K if p['g']=='confirmed']; print('confirmed',len(C),'other',len(K)-len(C),'Robo-AO looked and no comp',sum(p['robs'] for p in C))
ar=lambda f:np.round(np.percentile([f(p) for p in C],[0,16,50,84,100]),2)
print('dist',ar(lambda p:1000/p['plx'])); print('sep',ar(lambda p:p['sep'])); print('au',ar(lambda p:p['au'])); print('MA',ar(lambda p:p['MA'])); print('MF',ar(lambda p:p['MF'])); print('ruwe A',ar(lambda p:F(p['a'],'ruwe')),'F',ar(lambda p:F(p['f'],'ruwe'))); print('pm',ar(lambda p:math.hypot(F(p['a'],'pmra'),F(p['a'],'pmdec'))))
print('dr3: both entries',sum(all(p['d3']) and p['d3'][0]!=p['d3'][1] for p in C),'one/none',sum(not all(p['d3']) for p in C),'neither plx',sum(all(x!=x for x,_ in p['p3']) for p in C)); print('no SIMBAD entry',sum(not p['sim'] for p in C)); print(collections.Counter(s[1] for p in C for s in p['sim']).most_common(8))
json.dump(K,open('rdp/g.json','w'))
