"""Flux of every star in ASAS-SN g, by night and camera, next to the ZTF fading of the finding."""
import numpy as np,pandas as pd,os
L=[l.split() for l in open('d/list')];Z=pd.concat([pd.read_csv(f'entry/nights_{i}.csv') for i in(1,2,3)])
def asas(k,band='g'):
    f=f'd/{k}.asas'
    if not os.path.exists(f) or os.path.getsize(f)<5000:return None
    s=pd.read_csv(f,comment='#');s=s[s.flux_err.notna()&(s.band==band)&s.flux.notna()].copy();s['mjd']=s.bjd-2400000.5
    o=[]
    for c,q in s.groupby('camera'):
        m=q.flux.median();q=q.assign(rel=q.flux/m,er=q.flux_err/m);o.append(q) if len(q)>50 and m>0 else None
    if not o:return None
    s=pd.concat(o);s=s[(s.er<1)&s.quality.isin([0,1,2,4,2048])];return s
if __name__=='__main__':
    for k,i,_,_ in L:
        z=Z[Z.gaia_dr4==int(i)];s=asas(k);print('\n==',k,i,'ZTF nights',len(z),{f:len(q) for f,q in z.groupby('filter')},'ASAS-SN g',None if s is None else (len(s),round(s.flux.median(),3),'mJy, error %.3f'%s.er.median()))
        b=z[z.fade_mag>.25*z.fade_mag.max()].sort_values('mjd')
        # groups of faint ZTF nights
        e_=np.r_[0,np.flatnonzero(np.diff(b.mjd)>20)+1,len(b)];g=[b.iloc[x:y] for x,y in zip(e_[:-1],e_[1:])]
        for q in g:
            a,c=q.mjd.min(),q.mjd.max()
            t='ZTF %.0f-%.0f n%d max %.2f mag (%d%%)'%(a,c,len(q),q.fade_mag.max(),100*(1-10**(-.4*q.fade_mag.max())))
            if s is not None:
                j=s[(s.mjd>a-1)&(s.mjd<c+1)]
                if len(j):w=1/j.er**2;f=(w*j.rel).sum()/w.sum();t+=' | ASAS-SN n%d mean flux %.2f +- %.2f'%(len(j),f,w.sum()**-.5)
            if len(g)<14 or q.fade_mag.max()>.5*z.fade_mag.max():print('  ',t)
