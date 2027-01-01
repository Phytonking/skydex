"""How much light of a second, hotter star can sit in the LAMOST blue spectrum? Target = giant pattern (built from other cool giants) x smooth curve + c x a real star of the same plate.
Every control giant goes through the same fit with itself left out; stars are planted in all of them."""
import csv,sys,numpy as np
from lamv import rd,norm,shift,C
from astropy.io import fits
TW=[r['lamost_dr12_obsid'] for r in csv.DictReader(open('entry/lamost_dr12_12twins_metrics.csv'))];PL=['1046711017','1046711062','1046711089','1046711167','1046711177','1046711235'];T='1046711178'
LO,HI=3900,4600;L=np.arange(np.log(LO),np.log(HI),.00023);X=(L-L.mean())/(L[-1]-L.mean());B=(L>np.log(4300))&(L<np.log(4560))
ref=None
def get(i,hot=False):
    l,f,v,m=rd(i);g=(v>0)&np.isfinite(f);l,f=l[g],f[g]
    if hot:z=float(fits.getheader(f'd/lam/{i}.fits.gz')['Z'])*C
    else:z=0 if i==T else shift((l,norm(f,f*0+1)),ref,4200,5700)[0]
    y=np.interp(L,l-z/C,f);return y/y[B].mean()
l,f,v,m=rd(T);ref=(l,norm(f,f*0+1))
Y={i:get(i) for i in [T]+TW+PL}
HOT={'A2':'1046711184','A6':'1046711124','A7':'1046711173','F0':'1046711038','F5':'1046711039','F7':'1046711156','G3':'1046711123','G5':'1046711168'}
hot={k:get(i,True) for k,i in HOT.items()};tv=(float(fits.getheader(f'd/lam/{T}.fits.gz')['Z'])*C)
hot={k:np.interp(L,L+tv/C,y) for k,y in hot.items()}   # to the frame where all giants lie (the target's own)
P=np.array([X**k for k in range(6)])
def rect(y,t):   # y times smooth curve to look like t
    for _ in range(2):
        q=np.linalg.lstsq((P*y).T,t,rcond=None)[0];z=(q@P)*y
    return z
def fit(t,others,c,k=3):
    Z=np.array([rect(y,t) for y in others]);M=Z.mean(0);U=np.linalg.svd(Z-M,full_matrices=False)[2][:k];A=np.r_[P*M,U,c[None]].T;q=np.linalg.lstsq(A,t,rcond=None)[0];r=t-A@q;cB=q[-1]*c[B].mean();return cB/(t[B].mean()-cB),r.std()   # light of second star / light of giant, 4300-4560 A
if __name__=='__main__':
    ids=TW+PL;mad=lambda x:1.4826*np.median(abs(x-np.median(x)));rows=[]
    for k in(0,2,3,5):
        print('patterns on top of the mean giant:',k)
        for n,c in hot.items():
            r0,s=fit(Y[T],[Y[j] for j in ids],c,k);nu=np.array([fit(Y[i],[Y[j] for j in ids if j!=i],c,k)[0] for i in ids]);pl=[]
            for p in(.05,.1,.5):pl.append(np.median([fit((Y[i]+p*c)/(1+p),[Y[j] for j in ids if j!=i],c,k)[0]-u for i,u in zip(ids,nu)]))
            tp=fit((Y[T]+.1*c)/1.1,[Y[j] for j in ids],c,k)[0]-r0
            print('  %-3s target %+.3f | 18 giants: median %+.3f scatter %.3f sd %.3f largest %+.3f | planted .05 .10 .50 come back (extra) %.3f %.3f %.3f, in target .10 -> %.3f | left over %.3f'%(n,r0,np.median(nu),mad(nu),nu.std(),nu.max(),*pl,tp,s));rows.append([k,n,round(r0,4),round(np.median(nu),4),round(nu.std(ddof=1),4),round(nu.max(),4),round(pl[1],4)]+[round(x,4) for x in nu])
    w=csv.writer(open('light.csv','w'));w.writerow('patterns,star,target,giants_median,giants_sd,giants_max,planted_0.1_returns'.split(',')+ids);w.writerows(rows)
