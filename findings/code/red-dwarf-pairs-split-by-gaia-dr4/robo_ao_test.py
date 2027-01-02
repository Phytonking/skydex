import json,math,re,collections,numpy as np
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
Q=[]
for l in open('refs/wds/J_AJ_159_139.tsv'):
    t=l.split('\t')
    if len(t)>6 and re.match(r'^\s*[\d.]+$',t[0]): Q.append((float(t[0]),float(t[1]),t[5].strip(),t[2],t[3]))
q=np.array([x[:2] for x in Q]); print(len(Q),Q[0]); o=np.argsort(q[:,1]); q=q[o]; Q=[Q[i] for i in o]
def hit(p):
    a=p['a']; dt=17.5; d=F(a,'dec')-dt*F(a,'pmdec')/3.6e6; r=F(a,'ra')-dt*F(a,'pmra')/3.6e6/math.cos(math.radians(d)); lo,hi=np.searchsorted(q[:,1],[d-.002,d+.002]); return [Q[i] for i in range(lo,hi) if math.hypot((q[i,0]-r)*math.cos(math.radians(d)),q[i,1]-d)*3600<7]
for n,f in(('all b','rdp/b.json'),('c','rdp/c.json'),('g','rdp/g.json')):
    P=json.load(open(f)); H=[hit(p) for p in P if p['sep']<3]; print(n,len(H),'hits',sum(map(bool,H)),'with comps',sum(any(x[2] not in('','0') for x in h) for h in H))
P=json.load(open('rdp/g.json'))
import csv
for g in('confirmed','not confirmed'):
    C=[p for p in P if p['g']==g]
    for nm,f in(('ruweA',lambda p:F(p['a'],'ruwe')),('ruweF',lambda p:F(p['f'],'ruwe')),('snrF',lambda p:F(p['f'],'parallax')/F(p['f'],'parallax_error')),('snrA',lambda p:F(p['a'],'parallax')/F(p['a'],'parallax_error')),('Ga',lambda p:F(p['a'],'phot_g_mean_mag')),('visA',lambda p:F(p['xa_'] if 'xa_' in p else p.get('xa4'),'x')),('vis',lambda p:F(p['xf'] if isinstance(p.get('xf'),dict) else {},'visibility_periods_used')),('aen',lambda p:F(p['xf'] if isinstance(p.get('xf'),dict) else {},'astrometric_excess_noise')),('b',lambda p:abs(F(p['ph'][0],'b')))):
        v=[f(p) for p in C]; print(g,nm,'nan',sum(x!=x for x in v),np.round(np.nanpercentile(v,[2,16,50,84,98]),2) if any(x==x for x in v) else '')
