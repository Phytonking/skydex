"""Bent paths (acceleration) in Gaia DR4: the lithium stars and 11,893 ordinary ones."""
import csv,numpy as np
from tap import tap
from concurrent.futures import ThreadPoolExecutor
g=[r['source_id'] for r in csv.DictReader(open('d/g1.csv'))];J=[('li',','.join(g))]+[(f'b{k}',','.join(r['source_id'] for r in csv.DictReader(open(f'd/b{k}.csv')))) for k in range(4)]
def f(a):
    n,s=a;return tap(f"SELECT source_id,solution_type,significance FROM gaiadr4.nss_acceleration_astro WHERE source_id IN ({s})",f'd/acc_{n}.csv')
with ThreadPoolExecutor(5) as p:list(p.map(f,J))
for n,_ in J:print(n,sum(1 for _ in open(f'd/acc_{n}.csv'))-1,open(f'd/acc_{n}.csv').read()[:200] if n=='li' else '')
