import numpy as np,pandas as pd
from astropy.time import Time
_=0
def lcs(k):
    o=[]
    for b in 'gri':
        z=pd.read_csv(f'd/{k}.ztf_{b}');z=z[(z.catflags==0)&(z.magerr<.08)]
        for i,q in z.groupby('oid'):o.append(pd.DataFrame(dict(mjd=q.hjd-2400000.5,m=q.mag-q.mag.median(),e=np.hypot(q.magerr,.01),s='Z'+b,c=str(i)[-6:])))
    p=pd.read_csv(f'd/{k}.EPOCH_PHOTOMETRY')
    for a,b in(('g','G'),('bp','B'),('rp','R')):
        f=p[a+'_flux'];t=p[a+'_obs_time']-1802.5+56999.5;g=(f>0)&t.notna()&(p[a+'_flux_over_error']>10);o.append(pd.DataFrame(dict(mjd=t[g],m=-2.5*np.log10(f[g]/f[g].median()),e=.01,s='G'+b,c='G')))
    try:
        s=pd.read_csv(f'd/{k}.asas',comment='#');s=s[s.flux.notna()&s.quality.isin([0,1,2,4,2048])]
        for (c,b),q in s.groupby(['camera','band']):
            m=q.flux.median()
            if len(q)>40 and m>0:r=q.flux/m;o.append(pd.DataFrame(dict(mjd=q.bjd-2400000.5,m=1-r,e=q.flux_err/m*1.,s='A'+b,c=c)))
    except Exception as x:pass
    return pd.concat(o,ignore_index=True)
if __name__=='__main__':
    d8=lambda m:Time(m,format='mjd').iso[:10]
    for k in 'ab':
        d=lcs(k);print(k,d.groupby('s').agg(n=('m','size'),lo=('mjd','min'),hi=('mjd','max'),e=('e','median')).round(3).to_string())
        d['n']=np.floor(d.mjd);N=d[d.s.str[0]!='A'].groupby(['s','n']).agg(mjd=('mjd','mean'),m=('m','median')).reset_index();sd=N.groupby('s').m.transform(lambda x:1.48*np.median(abs(x-x.median())));l=N[(N.m>.09)&(N.m>5*sd)].sort_values('mjd');print(' '.join('%s/%.1f:%s%.2f'%(d8(a),a,s,m) for a,s,m in zip(l.mjd,l.s,l.m))[:3500])
