import json,collections,sys; sys.path[:0]=['lib']; from aip_tap import aq
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
N=json.load(open('dwd/d.json')); U=[]
for p in N:
    a,f=p['a'],p['f']; 
    if p['t'] not in('both','pcwd') or p['sep']<.65 or 1000/p['plx']<30: continue
    q=[F(x,'pseudocolour') for x in(a,f)]; m=min(q)
    p['cls']='close' if p['sep']<.75 else 'firm' if m>=1.45 else 'probable' if m>=1.38 else 'red?'
    U.append(p)
print(collections.Counter(p['cls'] for p in U)); print('red?',[(p['a']['source_id'],round(min(F(p['a'],'pseudocolour'),F(p['f'],'pseudocolour')),2)) for p in U if p['cls']=='red?'])
ids=[p[k]['source_id'] for p in U for k in 'af']
for t in('nss_resolved_pair','nss_resolved_pair_supp','optical_pair'):
    try:
        c=[r['column_name'] for r in aq(f"select column_name from tap_schema.columns where table_name='gaiadr4.{t}'")]; print(t,c[:14]); ic=[x for x in c if 'source_id' in x]; H=set()
        for i in range(0,len(ids),60):
            for x in ic:
                for r in aq(f"select {','.join(ic)} from gaiadr4.{t} where {x} in ({','.join(ids[i:i+60])})"): H.add(tuple(r[y] for y in ic))
        print(t,'hits',len(H)); s={i for h in H for i in h}
        for p in U: p[t]=p['a']['source_id'] in s or p['f']['source_id'] in s
    except Exception as e: print(t,repr(e)[:300])
json.dump(U,open('dwd/e.json','w')); print('in resolved',sum(p.get('nss_resolved_pair',0) for p in U),'optical',sum(p.get('optical_pair',0) for p in U))
