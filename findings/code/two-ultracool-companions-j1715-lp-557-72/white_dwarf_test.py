import json,math,numpy as np,pickle,warnings; warnings.filterwarnings('ignore')
from sparcl.client import SparclClient
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
Wd={r['source_id']:r for r in json.load(open('cwd/wd.json'))}; NB=json.load(open('dsp/nb.json')); Z=np.load('dsp/spec.npz')
for i in('3712955457380322048','4548303300550138112'):
    r=Wd[i]; p=min(NB[i],key=lambda x:abs(F(x,'dec')-F(r,'dec'))+abs(F(x,'ra')-F(r,'ra')))
    print(i,{k:r[k] for k in('ra','dec','parallax','parallax_error','pmra','pmra_error','pmdec','pmdec_error','phot_g_mean_mag','ruwe','visibility_periods_used')},'DR3',r['g3'])
    print('   A',{k:p[k] for k in p}); q=F(p,'parallax'); G=F(p,'phot_g_mean_mag'); print('   MG A',round(G+5*math.log10(q)-10,2),'MG B at A distance',round(F(r,'phot_g_mean_mag')+5*math.log10(q)-10,2),'sep au',round(1000/q*math.hypot((F(r,'ra')-F(p,'ra'))*math.cos(math.radians(F(r,'dec'))),F(r,'dec')-F(p,'dec'))*3600,1),'dv km/s',round(4.74*math.hypot(F(r,'pmra')-F(p,'pmra'),F(r,'pmdec')-F(p,'pmdec'))/q,2))
c=SparclClient(connect_timeout=20); H=json.load(open('dsp/ucd.json')); 
w,f,v=Z['4548303300550138112']; lam=np.arange(4100,7400,50)
def b(w,f,v,e): k=np.digitize(w,e); return np.array([(np.sum(f[m]*v[m])/v[m].sum(),v[m].sum()**-.5) if (m:=(k==j)&(v>0)&np.isfinite(f)).sum()>3 else (np.nan,np.nan) for j in range(1,len(e))]).T
q=b(w,f,v,lam); W=lam[:-1]+25; n8=lambda w,f:np.nanmedian(f[(w>7800)&(w<8400)]); s=n8(w,f)
bbwd=lambda T:(lambda x:(5500/x)**5*(math.exp(1.4388e8/5500/T)-1)/(np.exp(1.4388e8/x/T)-1))(W)
fn=10**(-.4*(20.1+48.6)); tot=fn*2.998e18/6200**2/1e-17; print('flux of a G=20.1 white dwarf near 6200 A',round(tot,2),'observed at 4500,5000,5500,6200',[round(float(np.nanmean(q[0][abs(W-l)<150])),2) for l in(4500,5000,5500,6200)])
for o,t in H:
    if not 7<=o[1]<=8: continue
    ids=[x['sparcl_id'] for x in c.find(outfields=['sparcl_id','specid'],constraints={'specid':t,'data_release':['DESI-DR1']},limit=50).records]
    R=[[np.array(x[k],float) for k in('wavelength','flux','ivar')] for x in c.retrieve(ids,include=['sparcl_id','flux','ivar','wavelength'],dataset_list=['DESI-DR1']).records]
    w2=R[0][0]; iv=sum(x[2] for x in R); f2=sum(x[1]*x[2] for x in R)/np.where(iv>0,iv,1); p=b(w2,f2,iv,lam); k=s/n8(w2,f2)
    if np.nanmedian(p[0]/p[1])<4: continue
    for T in(4500,):
        B=bbwd(T); m=np.isfinite(q[0]+p[0]); m&=abs(W-6563)>60; A=np.array([p[0][m],B[m]*tot]).T; sg=np.hypot(q[1][m],np.hypot(k*p[1][m],.07*q[0][m])); sol,*_=np.linalg.lstsq(A/sg[:,None],q[0][m]/sg,rcond=None); cov=np.linalg.inv((A/sg[:,None]).T@(A/sg[:,None]))
        print(o[0],o[2],'white dwarf fraction',round(sol[1],2),'+-',round(cov[1,1]**.5,2),'blue ratio obs/template 4300-5500',round(float(np.nanmean(q[0][(W>4300)&(W<5500)])/np.nanmean(k*p[0][(W>4300)&(W<5500)])),2))
