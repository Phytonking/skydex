import json,sys,collections,numpy as np,time; sys.path.insert(0,'lib'); from dr3pos import *
P=[p for p in json.load(open('rdp/b.json')) if not p['res'] and not p['opt']]; print('start',len(P),flush=True); need={p[k]['source_id']:p[k] for p in P for k in 'af'}; L=list(need.values()); M={}
M=dr3fast(L)
json.dump(M,open('rdp/m.json','w')); eb,S=lists(); out=[]; n=collections.Counter()
for p in P:
    m=[]
    for k in 'af': m.append(next((y for y in M[p[k]['source_id']] if abs(F(y,'phot_g_mean_mag')-F(p[k],'phot_g_mean_mag'))<.6 and y['d']<min(.35,p['sep']/2)),{}))
    i=[int(x.get('source_id') or 0) for x in m]; p['d3']=i; p['p3']=[(F(x,'parallax'),F(x,'parallax_error')) for x in m]; ok=[a==a and a/e>5 for a,e in p['p3']]
    if i[0] and eb.get(i[0])==i[1]: n['El-Badry by position']+=1; continue
    if all(i) and any(str(i[1]) in t[2] for t in S.get(i[0],[])): n['Shariat']+=1; continue
    if all(ok): n['both good in DR3']+=1; p['why']='both good'; continue
    out.append(p)
print(n,len(out)); print(np.histogram([p['sep'] for p in out],[.15,.25,.4,.65,1,1.5,2,3,5,10])); json.dump(out,open('rdp/c.json','w'))
