import json,re,glob,math,csv
C=json.load(open('rdp/j.json')); J=[(p['j'],p) for p in C]; H={}
ids={p[k]['source_id'] for p in C for k in 'af'}|{str(i) for p in C for i in p['d3'] if i}
for f in glob.glob('rdp/lit/*/*'):
    if f.endswith(('.pdf','.png','.eps','.jpg','.cls','.bst','.bib','.ps')): continue
    try: t=open(f,errors='replace').read()
    except Exception: continue
    pos=[]
    for m in re.finditer(r'(?<!\d)(\d\d)(\d\d)(\d\d)\.?(\d{0,2})\s*(\$?[-+−]\$?|\$-\$|--)\s*(\d\d)(\d\d)(\d\d)',t):   # J names
        g=m.groups(); s=-1 if '-' in g[4] or '−' in g[4] else 1; pos.append(((int(g[0])+int(g[1])/60+float(g[2]+'.'+(g[3] or '5'))/3600)*15,s*(int(g[5])+int(g[6])/60+(int(g[7])+.5)/3600),m.group(0)))
    for m in re.finditer(r'(\d\d)[ :](\d\d)[ :](\d\d\.?\d*)\s*[&,|\s]\s*(\$?[-+−]\$?|\$-\$|--)\s*(\d\d)[ :](\d\d)[ :](\d\d\.?\d*)',t):
        g=m.groups(); s=-1 if '-' in g[3] or '−' in g[3] else 1; pos.append(((int(g[0])+int(g[1])/60+float(g[2])/3600)*15,s*(int(g[4])+int(g[5])/60+float(g[6])/3600),m.group(0)))
    n=0
    for i in set(re.findall(r'(?<!\d)\d{15,19}(?!\d)',t))&ids: H.setdefault(i,set()).add(f); n+=1
    for (r,d),p in J:
        for q in pos:
            if abs(q[1]-d)<.0045 and math.hypot((q[0]-r)*math.cos(math.radians(d)),q[1]-d)*3600<15: H.setdefault(p['a']['source_id'],set()).add((f,q[2])); n+=1
    if pos or n: print(f,len(pos),n)
for k,v in H.items(): print(k,next((p['sim'][:1] for p in C if k in(p['a']['source_id'],p['f']['source_id'],*map(str,p['d3']))),None),list(v)[:4])
import numpy as np
# wider WDS look, 30 arcsec, and any WDS system sharing the star
W=[]
for l in open('refs/wds/w.txt',errors='replace'):
    m=re.search(r'(\d\d)(\d\d)(\d\d\.\d*)([+-])(\d\d)(\d\d)(\d\d\.?\d*)\s*$',l[112:])
    if m: h=m.groups(); W.append(((int(h[0])+int(h[1])/60+float(h[2])/3600)*15,(1 if h[3]=='+' else -1)*(int(h[4])+int(h[5])/60+float(h[6])/3600),l[:62].strip()))
a=np.array([w[:2] for w in W])
for p in C:
    r,d=p['j']; k=np.where((abs(a[:,1]-d)<.0167)&(np.hypot((a[:,0]-r)*math.cos(math.radians(d)),a[:,1]-d)*3600<60))[0]
    if len(k): print('WDS60',p['a']['source_id'],p['sim'][:1],round(1000/p['plx']),[W[i][2] for i in k][:3])
