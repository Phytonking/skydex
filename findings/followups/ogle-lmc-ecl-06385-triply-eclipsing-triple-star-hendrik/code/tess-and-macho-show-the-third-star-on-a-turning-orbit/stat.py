"""How special is 143.3 d for the TESS dips? Best dip of each sector (chosen without any period) against two-window schedules with shifted phase or other periods"""
import numpy as np
Z=np.load('d/srch.npy',allow_pickle=True); top=[]; cov=[]
for s,T,b,sd in Z:
    if not .2<sd<1.4: continue
    i=b[:,3].argmax(); top.append((s,b[i,0],b[i,3])); cov.append(b[:,0].min()); 
top=np.array(top); lims=[(b[:,0].min(),b[:,0].max(),b[:,0]) for s,T,b,sd in Z if .2<sd<1.4]
def count(P,E0,w=1.2):
    n=h=0
    for (s,t0,sc),(a,b,g) in zip(top,lims):
        k=np.round(((a+b)/2-E0)/P); 
        for j in (k-1,k,k+1):
            e=E0+j*P
            if a<=e<=b and (np.abs(g-e)<1.2).sum()>4: n+=1; h+=abs(t0-e)<w
    return h,n
if __name__=='__main__':
    print('A crossings, period 143.3, from the entry: best dip of the sector within 1.2 d in %d of %d covered'%count(143.3,9924.2)); print('B crossings: %d of %d'%count(143.3,9998.2))
    sh=np.arange(3,140.3,.25); c=np.array([count(143.3,9924.2+x) for x in sh]); print('same period, 550 other phases (at least 3 d away): most matches',c[:,0].max(),'mean share %.3f'%(c[:,0].sum()/c[:,1].sum()),'; phase of most:',sh[c[:,0].argmax()])
    from math import comb
    p=c[:,0].sum()/c[:,1].sum(); h,n=count(143.3,9924.2); print('chance of %d of %d at that share: %.1e'%(h,n,sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(h,n+1))))
    B=[]
    for P in np.arange(60,260,.05):
        for x in np.arange(0,P,.5): B.append((*count(P,9924.2+x,1.2),P,x)) if False else None
