"""All light of the star (ZTF, ASAS-SN, Gaia) near the two eclipses of every orbit."""
import numpy as np,pandas as pd
P=513.3;F=1429.0;S=F+22.7
def load():
    o=[]
    for b in 'gri':
        z=pd.read_csv(f'd/ztf_{b}.csv');z=z[(z.catflags==0)&(z.magerr<.05)]
        for i,q in z.groupby('oid'):
            if len(q)<20:continue
            f=10**(-.4*(q.mag-q.mag.median()));o.append(pd.DataFrame(dict(t=q.hjd-2457000+.0008,f=f,e=.010,s='Z'+b)))
    s=pd.read_csv('d/asas.csv',comment='#');s=s[(s.detected==1)&(s.flux_err<.05*s.flux)&s.quality.isin([0,1,2,4,2048])]
    for (c,b),q in s.groupby(['camera','band']):
        if len(q)<30:continue
        t=q.bjd.to_numpy()-2457000;f=q.flux.to_numpy();m=np.array([np.median(f[abs(t-x)<150]) for x in t]);r=f/m;sc=1.48*np.median(abs(r-1));k=abs(r-1)<.45;o.append(pd.DataFrame(dict(t=t[k],f=r[k],e=np.hypot(sc,0.002),s='A'+b)))
    p=pd.read_csv('d/EPOCH_PHOTOMETRY');o.append(pd.DataFrame(dict(t=p.g_obs_time-1802.5,f=p.g_flux/p.g_flux.median(),e=.002,s='G')));return pd.concat(o,ignore_index=True).sort_values('t').reset_index(drop=True)
def nights(d):
    o=[]
    for (s,n),q in d.groupby([d.s,np.floor(d.t*3)]):
        w=1/q.e**2;m=np.median(q.f) if len(q)>2 else (w*q.f).sum()/w.sum();o.append((s,q.t.mean(),m,max((w.sum())**-.5,.004 if s!='G' else .002),len(q)))
    return pd.DataFrame(o,columns='s,t,f,e,n'.split(',')).sort_values('t')
if __name__=='__main__':
    d=load();n=nights(d);n.to_csv('c_nights.csv',index=False,float_format='%.5f');print(d.groupby('s').size().to_dict(),n.groupby('s').e.median().round(4).to_dict())
    for nm,T in(('first',F),('second',S)):
        for k in range(-4,6):
            q=n[abs(n.t-T-k*P)<5]
            if len(q)==0:continue
            print(nm,'orbit',k,'BTJD %.1f'%(T+k*P),' '.join('%s%+.2f:%.3f(%d)'%(a.s,a.t-T-k*P,a.f,round(a.e*1000)) for a in q.itertuples()))
