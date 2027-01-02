"""200 more shuffles of the dates for the speed of the whole pair. Every result is printed as it comes."""
from test import *
if __name__=='__main__':
    x0,c0=fit(t,D,T,W,free=False);x,c=fit(t,D,T,W);sc=.769;real=(c0-c)/sc;S=[]
    with Pool(9) as p:
        for i,(a,w) in enumerate(p.imap(shuf,range(60,260),1)):S.append(((c0-a)/sc,w));print('shuffle %d gain %.1f w %+.2f'%(i+60,*S[-1]),flush=True)
    g,w=np.array(S).T;print('real gain %.1f; 200 more shuffles: median %.1f, 95%% %.1f, highest %.1f %.1f %.1f; as good as real %d, of these with w between -3 and 0: %d'%(real,np.median(g),np.percentile(g,95),*np.sort(g)[::-1][:3],(g>=real).sum(),((g>=real)&(w<0)&(w>-3)).sum()))
