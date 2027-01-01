"""Add the eclipsing pair: swings KC (bigger star), KD (smaller); which star is eclipsed at phase 0 (sign); K3 and Kp of the wide orbit free; templates and turning speeds."""
from fit import *
p=np.load('ab.npy')
def one(a):
    n,bA,bB,n2,bC,bD,KC,KD=a;return a,solve(V(p,(KC,KD)),[tpl(n,bA),tpl(n,bB),tpl(n2,bC),tpl(n2,bD)])
def wid(a):
    K3,Kp,c=a;T=[tpl('F9',8)]*2
    if c is not None:T=T+[tpl('F7',150),tpl('F7',90)]
    return a,solve(V(p,c,K3,Kp),T)
if __name__=='__main__':
    c0=solve(V(p),[tpl('F9',8)]*2)[0];print('two stars',c0)
    with Pool(9) as q:
        for nA in('F7','F9','G2'):
            for nB in('F9','G2','G8'):
                R=q.starmap(solve,[(V(p),[tpl(nA,x),tpl(nB,y)]) for x in(4,8,15,25) for y in(4,8,15,25)]);i=int(np.argmin([r[0] for r in R]));print(nA,nB,'b',(4,8,15,25)[i//4],(4,8,15,25)[i%4],round(R[i][0],1),np.round(R[i][1],3))
        G=[('F9',8,8,n2,bc,bd,KC,KD) for n2 in('F7','F9') for bc,bd in((150,90),(130,110)) for KC in range(-160,161,20) for KD in range(-320,321,40) if KC*KD>=0]
        R=q.map(one,G,chunksize=8);R.sort(key=lambda r:r[1][0])
        for a,r in R[:12]:print(a,round(r[0],1),np.round(r[1],3))
        for c in(None,R[0][0][6:]):
            print('wide swing, pair',c);Z=q.map(wid,[(k,-17.9,c) for k in np.arange(-20,41,4.)]);print(' '.join('%.0f:%.1f'%(a[0],r[0]) for a,r in Z))
