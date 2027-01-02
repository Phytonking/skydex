import sys,json,collections; sys.path.insert(0,'lib'); from dr3pos import *
U=[p for p in json.load(open('dwd/f.json')) if p['cls']!='red?']; M=dr3([p[k] for p in U for k in 'af'],rad=.4); eb,S=lists(); out=[]
for p in U:
    m=[]
    for k in 'af':
        x=next((y for y in M[p[k]['source_id']] if abs(F(y,'phot_g_mean_mag')-F(p[k],'phot_g_mean_mag'))<.6 and y['d']<min(.3,p['sep']/2)),{}); m.append(x)
    i=[int(x.get('source_id') or 0) for x in m]; p['d3']=i; p['p3']=[(F(x,'parallax'),F(x,'parallax_error')) for x in m]
    p['ebpos']=bool(i[0] and eb.get(i[0])==i[1]); tr=[t for t in S.get(i[0],[]) if str(i[1]) in t[2]] if all(i) else []; p['shar']=bool(p['shar'] or tr)
    ren=[str(a)!=p[k]['source_id'] for a,k in zip(i,'af')]
    if not(p['ebpos'] or p['shar']): out.append(p)
    elif p['ebpos'] or any(ren): print('KNOWN by position',p['a']['source_id'],p['f']['source_id'],i,p['ebpos'],p['shar'])
json.dump(out,open('dwd/r.json','w')); print(len(U),'->',len(out),collections.Counter(p['cls'] for p in out),'optical',sum(p['optical_pair'] for p in out),'resolved',sum(p['nss_resolved_pair'] for p in out))
print('second star without DR3 parallax',sum(not(p['p3'][1][0]==p['p3'][1][0]) for p in out),'either',sum(any(not a==a for a,_ in p['p3']) for p in out))
for p in out:
    if all(a==a and a/e>5 for a,e in p['p3']): print('both good in DR3, why not in EB?',p['a']['source_id'],p['f']['source_id'],f"{p['sep']:.2f}",p['p3'],f"dv{p['dv']:.2f}",p['optical_pair'])
