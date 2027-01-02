import json,sys,os; sys.path.insert(0,'lib'); import aip
O=json.load(open('wgh/a.json')); O.sort(key=lambda o:bool(o['res'])); ids=[o[k]['source_id'] for o in O for k in 'af']; ids=[i for i in dict.fromkeys(ids) if not os.path.exists(f'wgh/ep/{i}_EPOCH_ASTROMETRY.csv')]
for k in range(0,len(ids),180):
    for t in range(3):
        try: f,m=aip.fetch(ids[k:k+180],'EPOCH_ASTROMETRY','wgh/ep'); print(k,len(f),'missing',len(m),flush=True); break
        except Exception as e: print('err',str(e)[:150],flush=True)
