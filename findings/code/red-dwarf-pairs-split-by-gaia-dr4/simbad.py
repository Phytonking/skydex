import json,math,sys,collections,time,numpy as np; sys.path[:0]=['lib','run']; from concurrent.futures import ThreadPoolExecutor as T; import viz as V
V.M=['http://vizier.china-vo.org','http://vizier.china-vo.org']
exec(open('nbr/d.py').read().split("N=json.load")[0])
P=[p for p in json.load(open('rdp/e.json')) if p['sep']<3 and not p['wds'] and not p['skp']]
print('left',len(P),flush=True)
def j(r,ep): dt=2017.5-ep; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; return F(r,'ra')-dt*F(r,'pmra')/3.6e6/math.cos(math.radians(d)),d
Q=[j(p['a'],2000) for p in P]; SB=[[] for _ in P]
def sb(k):
    c=' or '.join(f"contains(point('ICRS',ra,dec),circle('ICRS',{Q[i][0]:.6f},{Q[i][1]:.6f},0.0035))=1" for i in range(k,min(k+15,len(P))))
    for t in range(4):
        r=tap(f"select main_id,otype,sp_type,nbref,ra,dec from basic where {c}")
        if not(r and 'ERR' in r[0]): return r
        time.sleep(3)
    return 'ERR'
bad=0
with T(4) as x: RR=list(x.map(sb,range(0,len(P),15)))
for n,r in enumerate(RR):
    if r=='ERR': bad+=1; continue
    for z in r:
        for i in range(n*15,min(n*15+15,len(P))):
            if math.hypot((F(z,'ra')-Q[i][0])*math.cos(math.radians(Q[i][1])),F(z,'dec')-Q[i][1])*3600<13: SB[i].append((z['main_id'],z['otype'],z['sp_type'],z['nbref']))
print('simbad failed',bad,'with entry',sum(map(bool,SB)),'double',sum(any(s[1] in('**','EB*','SB*') for s in x) for x in SB),flush=True)
for p,s in zip(P,SB): p['sim']=s
json.dump(P,open('rdp/f.json','w'))
def hl(i):
    a,d=j(P[i]['a'],2015.5)
    for t in range(3):
        try: return [dict(list(x.items())[:12]) for v in V.viz('J/ApJS/247/66/table4',f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+"&-c.rs=5",4).values() for x in v]
        except Exception: time.sleep(1)
    return 'ERR'
with T(8) as x:
    for n,r in enumerate(x.map(hl,range(len(P)))):
        P[n]['hl']=r
        if n%200==199: print(n,sum(bool(p.get('hl')) and p['hl']!='ERR' for p in P),sum(p.get('hl')=='ERR' for p in P),flush=True); json.dump(P,open('rdp/f.json','w'))
json.dump(P,open('rdp/f.json','w')); print('done HL',sum(bool(p['hl']) and p['hl']!='ERR' for p in P),'err',sum(p['hl']=='ERR' for p in P))
