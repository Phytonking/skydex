"""The dips, measured with new code. (1) Is the strength more than the same clock started anywhere else gives? (2) Do single dips scatter more than no-dip moments? (3) With nothing removed, and with waves from the light outside the dips."""
import numpy as np,lc;from lc import *
def dip(t,r,c,D=DUR,deg=2):
    h=t-c;a=abs(h);k=a<.42*D;o=(a>.6*D)&(a<.6*D+.4)
    if k.sum()<.6*.84*D*48.9 or min((o&(h<0)).sum(),(o&(h>0)).sum())<10:return None
    p=np.polyfit(h[o],r[o],deg);return -(r[k]-np.polyval(p,h[k])).mean()
def train(t,r,c0,per=P):return np.array([np.nan if (d:=dip(t,r,c0+n*per)) is None else d for n in range(-8,10)])
if __name__=='__main__':
    for col,N in(('PDCSAP_FLUX',40),('PDCSAP_FLUX',80),('SAP_FLUX',40),('PDCSAP_FLUX',0)):
        t,y,q=load(col);m=abs(phase(t))>.75*DUR
        if N:
            fr,a,_,_=waves(t[m],y[m],N);M=design(t[m]-t[m].mean()+t.mean(),fr);x=2*np.pi*np.outer(t-t[m].mean(),fr);F=np.hstack([np.cos(x),np.sin(x)]);M=F[m];r=y-F@np.linalg.lstsq(M,y[m],rcond=None)[0]
        else:r=y
        v=train(t,r,T0);v1=v[np.isfinite(v)];oth=np.array([np.r_[np.nanmean(w:=train(t,r,T0+x)),np.nanstd(w,ddof=1)] for x in np.linspace(1.,P-1,600)]);al=np.concatenate([w[np.isfinite(w)] for w in(train(t,r,T0+x) for x in np.linspace(1.,P-1,600))])
        k=np.arange(-8,10)[np.isfinite(v)];odd=k%2==1;s=oth[:,0].std();print('%s, %d waves taken out: mean %.0f ppm, scatter of the clock elsewhere %.0f -> %.1f sigma, strongest elsewhere %.1f; %d of %d dips darker; single dips scatter %.0f, no-dip moments %.0f ppm; odd %.0f even %.0f +- %.0f; half an orbit later %.0f; dips vary this much by chance: %.1f%%'%(col,N,v1.mean(),s,v1.mean()/s,oth[:,0].max()/s,(v1>0).sum(),len(v1),v1.std(ddof=1),al.std(),v1[odd].mean(),v1[~odd].mean(),al.std()*(1/odd.sum()+1/(~odd).sum())**.5,np.nanmean(train(t,r,T0+P/2)),100*(oth[:,1]>=v1.std(ddof=1)).mean()),flush=True)
        if N==40 and col[0]=='P':
            np.savez('d/clean.npz',t=t,r=r,q=q);print('   single dips',dict(zip(k.tolist(),np.round(v1).astype(int).tolist())))
