"""All 16 stars: loss of light near the Gaia dips carried forward and back with the orbit, in ASAS-SN, ASAS-3 and ZTF (not used by the finding except some ZTF), against the same test at other places in the orbit."""
import numpy as np,pandas as pd,os
cat=pd.read_csv('entry/giants-catalog.csv');dip=pd.read_csv('entry/giants-dips.csv');L=[l.split() for l in open('d/list')]
def ser(k):
    o=[]
    s=pd.read_csv(f'd/{k}.asas',comment='#');s=s[(s.detected==1)&(s.flux>0)&(s.flux_err<.12*s.flux)&s.quality.isin([0,1,2,4,2048])]
    for (c,b),q in s.groupby(['camera','band']):
        if len(q)<60:continue
        m=-2.5*np.log10(q.flux.to_numpy());m=m-np.median(m);sc=1.48*np.median(abs(m))
        if sc<.12:o.append(pd.DataFrame(dict(t=q.bjd.to_numpy()-2457000,m=m,s='A'+b)))
    if os.path.exists(f'd/{k}.a3'):
        d=[l.split() for l in open(f'd/{k}.a3') if l[:1]!='#' and l.strip()];d=np.array([(float(v[0])-7000,float(v[1+np.argmin([float(x) for x in v[6:11]])]),ord(v[11][0])) for v in d if v[11] in 'ABC']);d=d[d[:,1]<20];o.append(pd.DataFrame(dict(t=d[:,0],m=d[:,1]-np.median(d[:,1]),s='A3')))
    for b in 'gr':
        f=f'd/{k}.ztf_{b}'
        if os.path.exists(f):
            z=pd.read_csv(f);z=z[(z.catflags==0)&(z.magerr<.08)]
            for i,q in z.groupby('oid'):
                if len(q)>=30 and q.mag.median()>12.6:o.append(pd.DataFrame(dict(t=q.hjd-2457000,m=q.mag-q.mag.median(),s='Z'+b)))
    d=pd.concat(o);d['n']=np.floor(d.t*1);return d.groupby(['s','n']).agg(t=('t','mean'),m=('m','median'),c=('m','size')).reset_index()
if __name__=='__main__':
    for r,(k,i,_,_) in zip(cat.itertuples(),L):
        d=ser(k);P=r.orbit_days;D=dip[dip.gaia_dr4==r.gaia_dr4];print('\n',k,r.name,'P %.2f'%P,r.status,d.groupby('s').m.agg(['size','std']).round(3).to_dict('index') if 0 else '')
        for c in 'AB':
            q=D[D.conjunction==c]
            if len(q)==0:continue
            T=np.median(q.mjd-56999.5-q.cycle*P);ph=(d.t-T)/P;ph=(ph-np.round(ph))*P
            for s in d.s.unique():
                a=d[d.s==s];x=ph[d.s==s];n=abs(x)<2
                if n.sum()<1:continue
                v=a.m[n].mean();G=[a.m[abs(((a.t-T-u)/P+.5)%1-.5)*P<2].mean() for u in np.arange(12,P-12,4.)];print('  %s %s: %+.3f mag (%d nights, %d eclipses); same test elsewhere %+.3f +- %.3f, deeper: %d of %d'%(c,s,v,n.sum(),len(set(np.round((a.t[n]-T)/P))),np.nanmean(G),np.nanstd(G),np.nansum(np.array(G)>=v),len(G)))
