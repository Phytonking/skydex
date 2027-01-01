import json,sys,csv; sys.path[:0]=['run','lib']; from viz import viz
from concurrent.futures import ThreadPoolExecutor as T
K=json.load(open('hid/k2.json')); bad={r['companion_gaia_dr4_id'] for r in csv.DictReader(open('hid/dl/E17_subset.csv'))}|{r['primary_gaia_dr4_id'] for r in csv.DictReader(open('hid/dl/E17_subset.csv'))}
log=open('hid/nov.log').read().split('\n##')
def q(x):
    w,o=x['w'],x['o']; g=lambda src,z:viz(src,f"&-c={float(z['ra']):.5f}{float(z['dec']):+.5f}".replace('+','%2B')+"&-c.rs=3",9)
    try:
        W=g('J/ApJS/247/66',w);O=g('J/ApJS/247/66',o); a={r.get('Gaia') for t in W.values() for r in t}-{None}; b={r.get('Gaia') for t in O.values() for r in t}-{None}
        h=(list(W),sorted(a),sorted(b))
    except Exception as e: h='ERR'
    return h
for x,h in zip(K,T(4).map(q,K)):
    x['HL']=h=='ERR' and 'ERR' or bool(h[1] and h[2]); x['Badul']=x['w']['source_id'] in bad or x['o']['source_id'] in bad
    L=next((l for l in log if x['gf'] in l),''); kv='2019A&A...623A..72K' in L.split('\n  o')[0]
    x['KV19w']=kv
    print(x['gf'],x['w']['source_id'],'HL',x['HL'],h if h=='ERR' else h[1:],'Badul',x['Badul'],'KV19 on WD',kv,'off',x['off'] and round(x['off'],1),x['nss'])
json.dump(K,open('hid/k3.json','w')); print(sum(x['HL'] is True for x in K),'in HL;',sum(not(x['HL'] or x['Badul'] or x['KV19w']) for x in K),'left')
