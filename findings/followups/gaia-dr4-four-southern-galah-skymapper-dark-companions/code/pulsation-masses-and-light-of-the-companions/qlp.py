"""Download every QLP (and TESS-SPOC) light curve of the given TIC numbers from MAST."""
import sys,os,requests;from mast import q;from multiprocessing.pool import ThreadPool
def get(u):
    f='d/lc/'+u.split('/')[-1]
    if os.path.exists(f) and os.path.getsize(f)>5000:return 1
    for _ in range(3):
        try:
            r=requests.get('https://mast.stsci.edu/api/v0.1/Download/file?uri='+u,timeout=60)
            if r.content[:6]==b'SIMPLE':open(f,'wb').write(r.content);return 1
        except Exception:pass
    return 0
os.makedirs('d/lc',exist_ok=True);U=[]
for t in sys.argv[1:]:
    o=q('Mast.Caom.Filtered',dict(columns='obs_id,provenance_name,t_exptime,sequence_number,target_name,dataURL',filters=[dict(paramName='target_name',values=[t]),dict(paramName='obs_collection',values=['HLSP'])]));u=sorted({x['dataURL'] for x in o if x['provenance_name']=='QLP' and x['dataURL']});print(t,len(u),u[:1],flush=True);U+=u
with ThreadPool(8) as p:print(sum(p.map(get,U)),'of',len(U))
