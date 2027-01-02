"""(1) depth of TIC 453098720 straight from single eclipses, per half of the data; (2) the hint of a second eclipse of TIC 409883914, event by event; (3) where the middle of the second eclipse of TIC 453098720 lies."""
import numpy as np
from lc import cat
P,T=3.3798141,3838.00772
def prof(P,T,c,G,w,lo,hi,n,smin=0,smax=999):
    O={g:[] for g in G}
    for s,t,f in cat(n):
        if not smin<=s<=smax:continue
        x=(t-T)/P-c;k=np.round(x);x=(x-k)*P;dt=np.median(np.diff(t))
        for j in set(k[abs(x)<w]):
            m=k==j;b=m&(abs(x)>lo)&(abs(x)<hi)
            if (b&(x<0)).sum()<.5*(hi-lo)/dt or (b&(x>0)).sum()<.5*(hi-lo)/dt:continue
            p=np.polyfit(x[b],f[b],2)
            for g in G:
                a=m&(abs(x-g)<w)
                if a.sum():O[g].append(np.mean(f[a]/np.polyval(p,x[a])))
    return [(g,1-np.median(O[g]),1.25*1.48*np.median(abs(np.array(O[g])-np.median(O[g])))/len(O[g])**.5,len(O[g])) for g in G if len(O[g])>1]
if __name__=='__main__':
    G=np.arange(-.1,.101,.01).round(3)
    for a,b in((61,99),(87,97)):print('TIC 453098720 main, sectors %d-%d, days from the middle:'%(a,b),' '.join('%+.2f:%.4f'%r[:2] for r in prof(P,T,0,G,.005,.075,.2,'c',a,b)))
    Q=prof(P,T,.5,np.arange(-.1,.101,.01).round(3),.006,.075,.2,'c');print('second:',' '.join('%+.2f:%.4f'%r[:2] for r in Q),'| error %.5f'%np.median([r[2] for r in Q]))
    x=np.array([r[0] for r in Q]);y=np.array([r[1] for r in Q]);f=lambda a:np.sum((np.interp(x+a,x,y)-np.interp(-x+a,x,y))[abs(x)<.07]**2);A=np.arange(-.03,.0301,.0005);a=A[np.argmin([f(u) for u in A])];print('middle of the second eclipse at turn %.4f'%(.5+a/P))
    R=[]
    rng=np.random.default_rng(2)
    P2,T2=22.692773,3860.70058
    for c in(.4598,.5,.49,.48,.47):print('TIC 409883914 at turn %.4f:'%c,' '.join('%+.2f:%.4f'%r[:2] for r in prof(P2,T2,c,np.arange(-.12,.121,.03).round(2),.02,.1,.3,'d')))
    for s,t,f in cat('d'):
        x=(t-T2)/P2-.4598;k=np.round(x);x=(x-k)*P2
        for j in set(k[abs(x)<.05]):
            m=k==j;b=m&(abs(x)>.13)&(abs(x)<.35);a=m&(abs(x)<.05);p=np.polyfit(x[b],f[b],1);print('   S%d %.4f (%d)'%(s,1-np.mean(f[a]/np.polyval(p,x[a])),a.sum()),end='')
    print()
