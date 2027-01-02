import json,numpy as np,warnings; warnings.filterwarnings('ignore'); from sparcl.client import SparclClient
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=json.load(open('dsp/ucd.json')); c=SparclClient(connect_timeout=20); t2={t:tuple(h[0]) for h in H for t in h[1]}; L=list(t2); ids=[]
for i in range(0,len(L),100): ids+=[x['sparcl_id'] for x in c.find(outfields=['sparcl_id','specid'],constraints={'specid':L[i:i+100],'data_release':['DESI-DR1']},limit=5000).records]
S={}
for i in range(0,len(ids),60):
    for x in c.retrieve(ids[i:i+60],include=['sparcl_id','specid','flux','ivar','wavelength'],dataset_list=['DESI-DR1']).records: S.setdefault(t2[int(x['specid'])],[]).append([np.array(x[k],float) for k in('wavelength','flux','ivar')])
e=np.arange(6400,9800,10)
def b(w,f,v):
    k=np.digitize(w,e); return np.array([(np.sum(f[m]*v[m])/v[m].sum(),v[m].sum()**-.5) if (m:=(k==j)&(v>0)&np.isfinite(f)).sum()>3 else (np.nan,np.nan) for j in range(1,len(e))]).T
T=[]
for o,v in S.items():
    w=v[0][0]; iv=sum(np.nan_to_num(x[2]) for x in v); f=sum(np.nan_to_num(x[1]*x[2]) for x in v)/np.where(iv>0,iv,1); q=b(w,f,iv); m=(e[:-1]>8000)
    sn=np.nanmedian(q[0][m]/q[1][m])
    if sn>15: T.append((o[0],o[1],o[2],sn,q))
import collections; print(len(T),sorted(collections.Counter(t[1] for t in T).items()))
Z=np.load('dsp/spec.npz'); W=e[:-1]+5
def fit(q,lo=7000,hi=9200,excl=None):
    R=[]
    for n,t,s,sn,p in T:
        if n==excl: continue
        m=(W>lo)&(W<hi)&np.isfinite(q[0]+p[0]); m&=~((W>7590)&(W<7700))
        r=lambda x:x
        A=np.sum(q[0][m]*p[0][m])/np.sum(p[0][m]**2); d=(q[0][m]-A*p[0][m])/np.nanmean(q[0][m]); R.append((np.sqrt(np.mean(d**2)),t,s,n,A))
    return sorted(R)
# leave-one-out check
E=[];
for n,t,s,sn,p in T:
    r=fit(p,excl=n)[:5]; E.append((t,np.average([x[1] for x in r],weights=[1/x[0]**2 for x in r])))
E=np.array(E); print('leave-one-out scatter',np.round(np.std(E[:,1]-E[:,0]),2),'median',np.median(E[:,1]-E[:,0]),'M9-L2:',np.round(np.std((E[:,1]-E[:,0])[(E[:,0]>=9)&(E[:,0]<=12)]),2))
fig,ax=plt.subplots(6,1,figsize=(9,15))
for a,i in zip(ax,('3712955457380322048','4548303300550138112','5178643043192016128','2499893243716315264','3193429410030235392','5595796925895808')):
    q=b(*Z[i]); r=fit(q); x=r[:5]; print(i,'type',round(np.average([y[1] for y in x],weights=[1/y[0]**2 for y in x]),1),[(round(float(y[0]),3),y[2],y[3]) for y in x])
    a.plot(W,q[0],lw=1,color='#1c4e80'); p=next(t for t in T if t[0]==r[0][3]); a.plot(W,p[4][0]*r[0][4],lw=.8,color='#d6336c'); a.set_title(f'{i} vs {r[0][3]} {r[0][2]}',fontsize=9)
plt.tight_layout(); plt.savefig('dsp/ty.png',dpi=65)
import pickle; pickle.dump((W,T),open('dsp/tpl.pkl','wb'))
