"""Best swings of all three stars, masses, errors from redrawn dates, star types, halves."""
from three import *
import sys
grp=np.cumsum(np.r_[0,np.diff(t)>1]);UG=np.unique(grp);SI=np.sin(np.radians(93.425))
def solve(a):
    n,b,sel,ks=a;r=[];T=tpl(n,b)
    for k in ks:
        s=Three(k,T,T,sel);g,q,x=max((best(s,(ka,20,kb,0,-18.2)) for ka,kb in((80,80),(90,75))),key=lambda r:r[0]);r.append(np.r_[tot(s,g),q,x])
    r=np.array(r);p=np.polyfit(ks,r[:,0],2);k=np.clip(-p[1]/2/p[0],ks[0]-4,ks[-1]+4) if p[0]>0 else ks[r[:,0].argmin()];return np.r_[k,np.polyval(p,k),[np.polyval(np.polyfit(ks,c,1),k) for c in r.T[1:]]]
def masses(v):
    KC,_,KA,KP,KB=v[:5];c=1.03615e-7;mp=c*P*(KA+KB)**3;tt=c*P2*(1-E2**2)**1.5*(KC+KP)**3/SI**3;return np.array([mp*KB/(KA+KB),mp*KA/(KA+KB),mp,tt*KC/(KC+KP),tt*KP/(KC+KP)])
def show(l,v):m=masses(v);print('%-26s chi2 %.1f KC %.1f KA %.1f KB %.1f KP %.1f phase %+.4f g %.1f light %.3f %.3f | A %.2f B %.2f pair (2.9 d) %.2f pair (248 d) %.2f C %.2f'%(l,v[1],v[0],v[2],v[4],v[3],v[5]/100,v[6],v[7],v[8],*m),flush=True)
K3=(23,26,29)
if __name__=='__main__':
    al=list(range(len(D)))
    if sys.argv[1]=='a':
        ok=[j for j in al if np.median(D[j][1])>4.5]
        J=[('main (M0)',('M0',12,al,K3))]+[('%s, %d km/s'%(n,b),(n,b,al,K3)) for n,b in(('M0',6),('M0',20),('M2',12),('K5',12),('K3',12),('G8',12))]+[('without weak spectra',('M0',12,ok,K3)),('first half',('M0',12,al[:30],K3)),('second half',('M0',12,al[30:],K3))]
        with Pool(6) as p:
            for (l,_),v in zip(J,p.imap(solve,[x[1] for x in J],1)):show(l,v)
    else:
        A=[]
        for i in range(int(sys.argv[2])):rng=np.random.default_rng(i);g=rng.choice(UG,len(UG));A.append(('M0',12,np.concatenate([np.where(grp==x)[0] for x in g]),K3))
        with Pool(5) as p:R=np.array(p.map(solve,A,1))
        np.save('boot.npy',R);M=np.array([masses(v) for v in R]);pc=lambda x:'%.3f (%.3f to %.3f)'%tuple(np.percentile(x,[50,16,84]));print('redrawn dates',len(R),'| visits',len(UG))
        for l,x in zip(('KC','KA','KP','KB','phase/100','g','light A','light B'),R[:,[0,2,3,4,5,6,7,8]].T):print('  ',l,pc(x),'sd %.3f'%x.std())
        for l,x in zip(('A','B','pair, 2.9-d orbit','pair, 248-d orbit','C'),M.T):print('  mass',l,pc(x))
