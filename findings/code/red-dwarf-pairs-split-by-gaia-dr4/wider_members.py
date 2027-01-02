import json,math,collections,sys,csv; sys.path.insert(0,'lib'); from dr3pos import lists
import importlib.util; s=importlib.util.spec_from_file_location('a','rdp/a.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); import numpy as np
C=json.load(open('rdp/j.json')); ix={r['source_id']:i for i,r in enumerate(m.A)}; eb,S=lists(); out=[]
def find(da):
    n=0
    for p in C:
        r,d=float(p['a']['ra'])+da/math.cos(math.radians(float(p['a']['dec']))),float(p['a']['dec']); x=m.xyz(np.array([r]),np.array([d]))[0]; rad=min(20000*p['plx']/1000,1800)/206265
        for j in m.T.query_ball_point(x,rad):
            q=m.A[j]
            if q['source_id'] in(p['a']['source_id'],p['f']['source_id']) or m.ruwe_bad(j): continue
            sep=206265*np.linalg.norm(m.xyz(m.ra[j:j+1],m.de[j:j+1])[0]-x); au=sep*1000/m.px[j]; e=math.hypot(m.ep[j],float(p['a']['parallax_error']))
            if abs(m.px[j]-float(p['a']['parallax']))>max(4*e,.02*m.px[j]): continue
            dv=4.74*math.hypot(m.pa[j]-float(p['a']['pmra']),m.pd[j]-float(p['a']['pmdec']))/p['plx']
            if dv>42.1*math.sqrt(2.2/au)+p['dv']*.5+.3: continue
            n+=1
            if da==0: out.append((p,q,sep,au,dv))
    return n
m.ruwe_bad=lambda j:False
print('wider',find(0),'control',[find(x) for x in(.7,-.7,1.4)]); tri=collections.defaultdict(list)
for p,q,sep,au,dv in out: tri[p['a']['source_id']].append((q['source_id'],round(sep,1),round(au),round(float(q['phot_g_mean_mag']),1),round(dv,2)))
kn=sum(any(int(w[0]) in eb or int(w[0]) in S for w in v) for v in tri.values()); print('systems',len(tri),'wide member already in a pair list',kn,'with 2+ wider',sum(len(v)>1 for v in tri.values()))
json.dump(tri,open('rdp/t.json','w')); print([(k,v) for k,v in tri.items() if k in('6540497629960898304','1694304644825535232','2022635859338253312','6226404816184051456','4245621665121439232','6131404297124141056')])
