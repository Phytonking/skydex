import json,numpy as np,math,csv,warnings; warnings.filterwarnings('ignore'); from sparcl.client import SparclClient
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
X={k:v for k,v in json.load(open('dsp/x.json')).items() if 'ERR' not in v[0]}; t2g={int(h['TargetID']):g for g,v in X.items() for h in v}
c=SparclClient(connect_timeout=20); ids=[]; L=list(t2g)
for i in range(0,len(L),100): ids+=[(x['sparcl_id'],x['specid']) for x in c.find(outfields=['sparcl_id','specid'],constraints={'specid':L[i:i+100],'data_release':['DESI-DR1']},limit=5000).records]
print(len(X),'stars',len(L),'targets',len(ids),'spectra'); S={}
for i in range(0,len(ids),60):
    for x in c.retrieve([a for a,_ in ids[i:i+60]],include=['sparcl_id','specid','flux','ivar','wavelength','spectype'],dataset_list=['DESI-DR1']).records:
        S.setdefault(t2g[int(x['specid'])],[]).append((np.array(x['wavelength']),np.array(x['flux'],float),np.array(x['ivar'],float)))
O={}
for g,v in S.items():
    w=v[0][0]; fi=sum(np.nan_to_num(f*i) for _,f,i in v); iv=sum(np.nan_to_num(i) for *_,i in v); O[g]=np.array([w,np.where(iv>0,fi/np.where(iv>0,iv,1),np.nan),iv])
np.savez('dsp/spec.npz',**O); print(len(O))
