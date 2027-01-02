import json,math,importlib.util,sys,csv,numpy as np; sys.path.insert(0,'lib')
s=importlib.util.spec_from_file_location('a','rdp/a.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); from aip_tap import aq
P=[x for x in m.pairs(0,0) if x[2]<3]; O=[dict(a=m.A[a],f=m.A[f],sep=s,plx=p,au=au,dv=dv,MA=float(m.MG[a]),MF=float(m.MG[f]),exp=39.48*.15/au**2*p) for a,f,s,p,au,dv,e in P]; print('pairs',len(O))
O=[o for o in O if o['exp']>.5]; print('pull>0.5',len(O)); ids=[o['a']['source_id'] for o in O]; res={}
for t in('nss_resolved_pair','nss_resolved_pair_supp'):
    for i in range(0,len(ids),250):
        for c,d in(('source_id','source_id_secondary'),('source_id_secondary','source_id')):
            for r in aq(f"select source_id,source_id_secondary,solution_type from gaiadr4.{t} where {c} in ({','.join(ids[i:i+250])})"): res[frozenset((r['source_id'],r['source_id_secondary']))]=(t,r['solution_type'])
for o in O: o['res']=res.get(frozenset((o['a']['source_id'],o['f']['source_id'])))
import collections; print(collections.Counter(str(o['res']) for o in O)); json.dump(O,open('wgh/a.json','w'),default=float)
N=[o for o in O if not o['res']]; print('not ESA',len(N),'dist',np.percentile([1000/o['plx'] for o in N],[0,25,50,75,100]).round(),'G A',np.percentile([float(o['a']['phot_g_mean_mag']) for o in N],[0,25,50,75,100]))
