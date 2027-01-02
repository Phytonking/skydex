"""All light of both stars from ZTF, ASAS-SN and Gaia, in magnitudes against each series' own middle."""
import sys,numpy as np,pandas as pd
def load(k):
    o=[]
    for b in 'gri':
        z=pd.read_csv(f'd/{k}.ztf_{b}')
        if len(z)==0:continue
        z=z[(z.catflags==0)&(z.magerr<.08)]
        for i,q in z.groupby('oid'):
            if len(q)>=30:o.append(pd.DataFrame(dict(t=q.hjd-2457000+.0008,m=q.mag-q.mag.median(),e=np.hypot(q.magerr,.008),s='Z'+b)))
    s=pd.read_csv(f'd/{k}.asas',comment='#');s=s[(s.detected==1)&(s.flux>0)&(s.flux_err<.12*s.flux)&s.quality.isin([0,1,2,4,2048])]
    for (c,b),q in s.groupby(['camera','band']):
        if len(q)<40:continue
        m=-2.5*np.log10(q.flux.to_numpy());m=m-np.median(m);sc=1.48*np.median(abs(m));g=abs(m)<1.;o.append(pd.DataFrame(dict(t=q.bjd.to_numpy()[g]-2457000,m=m[g],e=sc,s='A'+b)))
    p=pd.read_csv(f'd/{k}.EPOCH_PHOTOMETRY')
    for a,b in(('g','G'),('bp','B'),('rp','R')):
        f=p[a+'_flux'];t=p[a+'_obs_time']-1802.5;g=(f>0)&t.notna()&(p[a+'_flux_over_error']>20);o.append(pd.DataFrame(dict(t=t[g],m=-2.5*np.log10(f[g]/f[g].median()),e=.006,s='G'+b)))
    return pd.concat(o,ignore_index=True).sort_values('t').reset_index(drop=True)
if __name__=='__main__':
    for k,P,T in(('cep',210.61,None),('aql',730.2,None)):
        d=load(k);print(k,d.groupby('s').agg(n=('t','size'),lo=('t','min'),hi=('t','max'),sd=('m','std'),e=('e','median')).round(3).to_string())
        nb=30 if k=='cep' else 40;ph=(d.t%P)/P;b=np.floor(ph*nb)
        for s in('Zg','Zr','Ag','AV','GG'):print(s,' '.join('%.3f:%+.3f'%((i+.5)/nb,d.m[(b==i)&(d.s==s)].median()) for i in range(nb) if ((b==i)&(d.s==s)).sum()>2))
