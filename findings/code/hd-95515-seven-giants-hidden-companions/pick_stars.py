import sys,json,math,numpy as np; sys.path[:0]=['lib']
TT=np.array([(3.0,1.3),(4.0,1.10),(4.6,1.0),(5.5,.88),(6.3,.78),(7.0,.70),(7.6,.64),(8.2,.58),(8.9,.50),(9.5,.43),(10.1,.36),(10.8,.28),(11.6,.20),(12.3,.16),(13.3,.12),(14.5,.10),(16,.08)])
R=json.load(open('tri/b.json')); J=[]; DONE={x['id'] for f in('tri/c.json','tr2/c.json','tr3/c.json') for x in json.load(open(f))}
for r in R:
    ac='Accel' in r['solution_type'] or 'Jerk' in r['solution_type']
    if r['known'] or not r['bp_rp'] or r['source_id'] in DONE or r['sep']<.6 or r['sc']<1: continue
    p=float(r['parallax']); G=float(r['phot_g_mean_mag']); M=G+5*math.log10(p)-10; c=float(r['bp_rp']); ms=np.interp(c,[.3,.6,.82,1.0,1.3,1.7,2.0,2.5,3.0],[2.7,3.8,4.7,5.6,6.9,8.0,8.9,10.4,12.])
    if not(M<ms-1.5 or M<2.5): continue   # leave out giants
    J.append(dict(id=r['source_id'],mate=r['source_id_secondary'],p=p,G=G,M=M,col=c,over=ms-M,m=float(np.interp(M,TT[:,0],TT[:,1])),sep=r['sep'],sc=r['sc'],typ=r['solution_type'],exo=r['exo'],ra=r['ra'],dec=r['dec'],k=''))
print(len(J),'p>5:',sum(j['p']>5 for j in J),'in exopost',sum(bool(j['exo']) for j in J)); json.dump(J,open('tr4/c.json','w'))
