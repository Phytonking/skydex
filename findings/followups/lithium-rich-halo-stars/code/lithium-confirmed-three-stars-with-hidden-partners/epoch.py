"""Gaia DR4 passes of the lithium stars and of one twin each."""
import csv,os,requests,time
from concurrent.futures import ThreadPoolExecutor
os.makedirs('d/ea',exist_ok=True);R=list(csv.DictReader(open('pick.csv')));G={}
for r in R:G.setdefault(r['li_star'],[]).append(r['gaia'])
ids=list(G)+[g[1] for g in G.values()]
def f(i):
    p=f'd/ea/{i}.csv'
    if os.path.exists(p):return 1
    for _ in range(3):
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(ID='Gaia DR4 '+i,RETRIEVAL_TYPE='EPOCH_ASTROMETRY',FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD'),timeout=60)
            if r.ok and r.text.startswith('solution_id'):open(p,'w').write(r.text);return 1
        except Exception:pass
        time.sleep(1)
    return 0
with ThreadPoolExecutor(5) as p:print(sum(p.map(f,ids)),'of',len(ids))
