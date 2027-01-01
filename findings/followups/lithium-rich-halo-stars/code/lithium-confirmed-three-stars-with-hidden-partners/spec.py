"""Fetch DESI spectra one by one through NOIRLab's SPARCL service; keeps flux, weight, wavelength."""
import csv,sys,os,time,json,requests,numpy as np
from concurrent.futures import ThreadPoolExecutor
U='https://astrosparcl.datalab.noirlab.edu/api/';os.makedirs('d/sp',exist_ok=True)
ids=[r['targetid'] for r in csv.DictReader(open(sys.argv[1]))];ids=[i for i in dict.fromkeys(ids) if not os.path.exists(f'd/sp/{i}.npy')]
def get(b):
    for k in range(4):
        try:
            r=requests.post(U+'find/?limit=500',json=dict(outfields=['sparcl_id','targetid'],search=[['data_release','DESI-DR1'],['targetid',*map(int,b)]]),timeout=60).json()[1:];m={}
            for x in r:m.setdefault(x['targetid'],[]).append(x['sparcl_id'])
            q=requests.post(U+'spectras/?include=sparcl_id,flux,ivar,wavelength,targetid&format=json&limit=200&dataset_list=DESI-DR1',json=[y for l in m.values() for y in l],timeout=90).json()[1:];best={}
            for x in q:                # several spectra of one star: keep the sharpest near 6700 A
                a=np.array([x['wavelength'],x['flux'],x['ivar']],'f4');k=(a[0]>6600)&(a[0]<6800);sn=float(np.median(a[1][k]*np.sqrt(np.maximum(a[2][k],0))))
                if sn>best.get(x['targetid'],(-1,))[0]:best[x['targetid']]=(sn,a)
            for t,(_,a) in best.items():np.save(f'd/sp/{t}.npy',a)
            return len(best)
        except Exception as e:err=repr(e)[:150];time.sleep(2)
    print(err);return 0
t=time.time();B=[ids[i:i+12] for i in range(0,len(ids),12)]
with ThreadPoolExecutor(5) as p:print(sum(p.map(get,B)),'of',len(ids),round(time.time()-t),'s')
