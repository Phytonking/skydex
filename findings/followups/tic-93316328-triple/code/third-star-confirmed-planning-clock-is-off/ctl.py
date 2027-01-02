"""The same season clocks for other eclipsing pairs within 5 degrees, same ASAS-SN g data: is the 2026 lateness an error of the survey clock?"""
import glob,multiprocessing as mp,numpy as np,pandas as pd
import seas
C=pd.read_csv('d/ctl.csv',dtype={'source_id':str}).set_index('source_id')
def one(i):
    s=pd.read_csv(f'd/ctl_{i}.csv',comment='#')
    s=s[(s.band=='g')&(s.detected==1)&(s.flux_err<.03*s.flux)&s.quality.isin([0,1,2,4,2048])];t,f,c=s.bjd.to_numpy()-2457000,s.flux.to_numpy(),s.camera.to_numpy().astype(str)
    if len(t)<800:return i,None
    P=1/C.frequency[i];n=np.median(f);l=np.log(f/n);k=abs(l)<1.5;t,f,c,l=t[k],f[k],c[k],l[k]
    tr=P+np.arange(-400,401)*P*P/3000/40;z=[]
    for p in tr:
        X=np.column_stack([np.ones(len(t)),seas.four(t/p%1,5)]);z.append(np.linalg.lstsq(X,l,rcond=None)[1][0])
    P=tr[int(np.argmin(z))];B=seas.blocks(t);k=np.bincount(B)[B]>=60;t,f,c=t[k],f[k],c[k];B=np.unique(B[k],return_inverse=True)[1]
    for q in range(3):
        seas.P0=P;sh,co,r,g,d,sc=seas.fit(t,f,c,B,lambda t:0.);e=np.hypot(seas.err(t,r,g,d,B),.3);tm=np.array([t[B==b].mean() for b in range(B.max()+1)]);k=tm<3600;q_=np.polyfit(tm[k],sh[k],1,w=1/e[k]);P+=q_[0]*P/1440*(1)
    y=sh-np.polyval(q_,tm);l6=tm>4050;w=1/e**2;a=(w*y)[l6].sum()/w[l6].sum();return i,(P,sc,len(t),np.sqrt(np.average(y[k]**2,weights=w[k])),a,np.hypot(w[l6].sum()**-.5,np.sqrt(np.average(y[k]**2,weights=w[k]))/np.sqrt(max(1,l6.sum()))))
if __name__=='__main__':
    ids=[f.split('_')[1][:-4] for f in sorted(glob.glob('d/ctl_*.csv'))]
    with mp.Pool(8) as po:R=po.map(one,ids,chunksize=1)
    print('Gaia source | period d | noise | scatter of season clocks to Oct 2024 (min) | 2026 off the line of 2018-2024 (min)')
    for i,r in R:print(i,'(V1355 Aql)' if i=='4321412719641946496' else '',None if r is None else '%.6f %.3f n %d scatter %.2f | 2026 %+.2f +- %.2f'%r)
