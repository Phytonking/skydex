"""How often does an ordinary star of this kind get a Gaia DR4 orbit or a bend in its path? 10,000 pool stars with the same brightness spread."""
import csv,sys,numpy as np
from tap import tap
from concurrent.futures import ThreadPoolExecutor
g={r['source_id']:float(r['phot_g_mean_mag']) for r in csv.DictReader(open('d/g1.csv'))}
P=[r for r in csv.DictReader(open('d/pool.csv')) if r['source_id'] not in g and r['source_id'] not in('','0')];rng=np.random.default_rng(1);ids=sorted({P[i]['source_id'] for i in rng.choice(len(P),12000,replace=False)})
def q(k):
    s=','.join(ids[k::4]);ok=tap(f"SELECT source_id,phot_g_mean_mag,ruwe FROM gaiadr4.gaia_source WHERE source_id IN ({s})",f'd/b{k}.csv');ok2=tap(f"SELECT source_id,solution_type,period,period_error,significance,semi_major_axis FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({s})",f'd/n{k}.csv');return ok,ok2
with ThreadPoolExecutor(4) as p:print(list(p.map(q,range(4))))
