"""The swing of C too: free by a parabola over several values. Errors from redrawn dates; star types; halves; orbit shapes."""
from three import *
import sys
grp=np.cumsum(np.r_[0,np.diff(t)>1]);UG=np.unique(grp);SI=np.sin(np.radians(103.973))
def solve(a):
    ta,tb,ba,bb,sel,W,ks=a;r=[]
    for k in ks:
        s=Three(k,tpl(ta,ba),tpl(tb,bb),sel,W_=W);g,q,x=best(s,(105,15,142,0,-41.5));r.append(np.r_[tot(s,g),q,x])
    r=np.array(r)
    p=np.polyfit(ks,r[:,0],2);k=np.clip(-p[1]/2/p[0],20,48) if p[0]>0 else ks[r[:,0].argmin()];v=np.array([np.interp(k,ks,c) if ks[0]<=k<=ks[-1] else np.polyval(np.polyfit(ks,c,1),k) for c in r.T]);return np.r_[k,np.polyval(p,k),v[1:]]     # KC chi2 KA KP KB phase g shareA shareB
def masses(v,e=.20106,P2=283.4433):
    KC,_,KA,KP,KB=v[:5];c=1.03615e-7;mp=c*P*(KA+KB)**3;tt=c*P2*(1-e*e)**1.5*(KC+KP)**3/SI**3;return np.array([KA/KB,mp,tt*KC/(KC+KP),tt*KP/(KC+KP),tt])   # mass ratio B/A, pair from the 1.28-d orbit (edge on), pair and C from the 283-d orbit
K5=(24,28,32,36,40);K3=(25,31,37)
def show(l,v):m=masses(v);print('%-34s chi2 %.1f KC %.1f KA %.1f KP %.1f KB %.1f phase %+.4f g %.1f light %.3f %.3f | B/A %.2f pair (inner) %.2f pair (outer) %.2f C %.2f'%(l,v[1],v[0],*v[2:5],v[5]/100,*v[6:],*m[:4]),flush=True)
if __name__=='__main__':
    al=list(range(len(D)));BT=('F7','G2',40,40)
    if sys.argv[1]=='a':
        sb=kep(t,281.8045,.11874,np.radians(324.921),936.875-69.5264)
        J=[('main',(*BT,al,W_,K5)),('velocity-orbit shape of Gaia',(*BT,al,sb,K5)),('without the weak spectrum',(*BT,[j for j in al if j!=11],W_,K5)),('first half',(*BT,al[:12],W_,K5)),('second half',(*BT,al[12:],W_,K5))]
        J+=[('%s + %s, %d and %d km/s'%(x,y,a,b),(x,y,a,b,al,W_,K3)) for x,y,a,b in(('F5','G2',40,40),('F2','G2',50,30),('F9','G2',40,40),('G2','G8',40,40),('F7','F7',40,40),('F7','G8',40,40),('F7','K3',40,40),('F7','G2',30,40),('F7','G2',50,40),('F7','G2',60,40),('F7','G2',40,20),('F7','G2',40,60))]
        with Pool(9) as p:
            for (l,_),v in zip(J,p.imap(solve,[x[1] for x in J],1)):show(l,v)
    else:
        n=int(sys.argv[2]);A=[]
        for i in range(n):rng=np.random.default_rng(i);g=rng.choice(UG,len(UG));A.append((*BT,np.concatenate([np.where(grp==x)[0] for x in g]),W_,K3))
        with Pool(5) as p:R=np.array(p.map(solve,A,1))
        np.save('boot3.npy',R);M=np.array([masses(v) for v in R]);pc=lambda x:'%.3f (%.3f to %.3f)'%tuple(np.percentile(x,[50,16,84]))
        print('redrawn dates',n,'| groups',len(UG))
        for l,x in zip(('KC','KA','KP','KB','phase/100','g','light A','light B'),R[:,[0,2,3,4,5,6,7,8]].T):print('  ',l,pc(x),'sd %.3f'%x.std())
        for l,x in zip(('mass ratio B/A','pair, 1.28-d orbit','pair, 283-d orbit','C','all'),M.T):print('  ',l,pc(x))
        print('   KP <= 0: %d; lowest KP %.1f; KP 2.5-97.5%%: %s'%((R[:,3]<=0).sum(),R[:,3].min(),np.percentile(R[:,3],[2.5,97.5]).round(1)))
