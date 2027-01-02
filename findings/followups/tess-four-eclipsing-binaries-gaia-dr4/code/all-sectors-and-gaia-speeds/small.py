"""Second eclipses: sectors folded on the final clocks. Every event is measured against its own surroundings, then the middle value of the events is taken."""
import numpy as np
from lc import cat
CL={'a':(65.822433,3847.11438,.07,.2),'c':(3.3798133,3838.00746,.035,.12),'d':(22.692773,3860.70058,.05,.13)}
def depth(n,c,P,T,w,g):
    o=[]
    for s,t,f in LC[n]:
        x=(t-T)/P-c;k=np.round(x);x=(x-k)*P
        for j in set(k[abs(x)<w]):
            m=(k==j);a=m&(abs(x)<w);b=m&(abs(x)>g)&(abs(x)<g+.2)
            dt=np.median(np.diff(t))
            if a.sum()<w/dt or (b&(x<0)).sum()<.08/dt or (b&(x>0)).sum()<.08/dt:continue
            p=np.polyfit(x[b],f[b],1);o.append(1-np.mean(f[a]/np.polyval(p,x[a])))
    o=np.array(o);return (np.median(o),1.25*1.48*np.median(abs(o-np.median(o)))/max(len(o),1)**.5,len(o)) if len(o)>1 else (np.nan,np.nan,len(o))
if __name__=='__main__':
    LC={n:cat(n) for n in CL}
    for n,(P,T,w,g) in CL.items():
        st=w/P;G=np.arange(.05,.95,st);R=np.array([(c,*depth(n,c,P,T,w,g)) for c in G]);R=R[np.isfinite(R[:,1])&(R[:,3]>=2)];sd=1.48*np.median(abs(R[:,1]-np.median(R[:,1])));i=np.argsort(-R[:,1])[:7];print(n,'places',len(R),'usual scatter %.5f'%sd,'deepest:',' | '.join('turn %.4f %.5f +- %.5f (%d events)'%tuple(R[k]) for k in i))
        if n=='c':
            print('   around half a turn:',' '.join('%.3f:%.4f'%(c,depth(n,c,P,T,.02,.1)[0]) for c in np.arange(.465,.536,.005)))
else:LC={n:cat(n) for n in CL}
