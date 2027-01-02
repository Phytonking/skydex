"""Gaia positions of 60 ordinary stars near TIC 198487336 (ESA)."""
import csv,os,requests
from concurrent.futures import ThreadPoolExecutor
I=[r['source_id'] for r in csv.DictReader(open('actl.csv')) if r['source_id']!='1691722957162638464']
def get(i):
    f=f'd/ac/EPOCH_ASTROMETRY_{i}.csv'
    if not os.path.exists(f):
        v=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(ID='Gaia DR4 '+i,FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_ASTROMETRY'),timeout=90).text;open(f,'w').write(v)
os.makedirs('d/ac',exist_ok=True)
with ThreadPoolExecutor(6) as p:list(p.map(get,I))
