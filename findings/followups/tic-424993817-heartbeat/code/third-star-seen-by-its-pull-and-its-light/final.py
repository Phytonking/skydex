"""Final three-star fit (templates F5 + F5 + G8), and its controls. argument: fit | scan | boot | plant"""
import sys,tri
from tri import *
T3=[tpl('F5',25),tpl('F5',25),tpl('G8',8)];FO=(9,10,11,12)
Xs=X0.copy();Xs[:9]=[-.7,.024,.248,937.83,106.9,106.1,32.6,6.1,18.]
def val(a):
    x,T,sel,fix=a;return go(a)
def scanC(a):
    x,dv,b=a;V=vel(x);V[2]=V[2]+dv;c2=solve(V[:2],T3[:2])[0];c,s=solve(V,[*T3[:2],tpl('G8',b)]);return (c2-c)/SC,s[2]
def plant(a):
    s,f3,kind=a;rng=np.random.default_rng(500+s);x=np.load('final.npy').copy();V=vel(x);Tr=[tpl('F4',25),tpl('F4',25),tpl('F9',5)];st=[.45*(1-f3/2),.42*(1-f3/2),f3];N=[]
    if kind=='noKO':x[7]=0;V=vel(x)
    for j,(lw,W,Q,q) in enumerate(D):
        u=sum(k*np.interp(lw-v[j]/C,*t_) for k,v,t_ in zip(st,V,Tr))*W+rng.normal(size=len(lw))*SC**.5;N.append((lw,W,Q,u-Q@(Q.T@u)))
    old=D[:];D[:]=N
    try:
        y=x+rng.normal(size=13)*S*.3*np.array([1]*9+[0]*4);y[7:9]=Xs[7:9];r2=go((y,T3[:2],None,(8,)+FO));r3=go((y,T3,None,FO));s3=solve(vel(r3[1]),T3)[1]
    finally:D[:]=old
    return r2[0]-r3[0],s3[2]/s3.sum(),r3[1][7],r3[1][8],r3[1][4],r3[1][5]
if __name__=='__main__':
    m=sys.argv[1];n=len(D);i=np.arange(n)
    with Pool(9) as p:
        if m=='fit':
            J=[(Xs,T3,None,()),(Xs,T3[:2],None,(8,)),(Xs,T3,i[i%2==0],FO),(Xs,T3,i[i%2==1],FO),(Xs,T3[:2],i[i%2==0],(8,)+FO),(Xs,T3[:2],i[i%2==1],(8,)+FO)];z=Xs.copy();z[7]=0;J+=[(z,T3,None,(7,)+FO)];z=Xs.copy();z[8]=0;J+=[(z,T3,None,(8,)+FO)];J+=[(Xs,T3,i[np.abs(outer(X0,t))<.5],(7,8)+FO),(Xs,T3[:2],i[np.abs(outer(X0,t))<.5],(7,8)+FO)]
            R=p.map(go,J,chunksize=1);np.save('final.npy',R[0][1]);L=['three stars','two stars','odd, 3','even, 3','odd, 2','even, 2','KO=0','K3=0','away from closest approach, 3','same, 2']
            for l,r,j in zip(L,R,J):
                a=solve(vel(r[1])[:len(j[1])],j[1],True,j[2]);print('%-30s chi2 %.1f'%(l,r[0]),np.round(r[1],3).tolist(),'strengths',np.round(a[1],3).tolist(),'+-',round(a[2][-1]*SC**.5,4))
        if m=='scan':
            x=np.load('final.npy')
            for b in(8,30):
                v=np.arange(-240,241,12);r=p.map(scanC,[(x,d,b) for d in v]);print('third star shifted by dv, turning',b,':',' '.join('%d:%.0f(%.3f)'%(d,q[0],q[1]) for d,q in zip(v,r)))
            J=[]
            for d in np.arange(0,1,1/18):
                y=Xs.copy();y[11]+=d*y[9];J.append((y,T3[:2],None,(8,)+FO))
            z=Xs.copy();z[7]=0;J.append((z,T3[:2],None,(7,8)+FO));R=p.map(go,J,chunksize=1);print('gain of a moving centre against the date of closest approach (fraction of 1162 d later):',' '.join('%.2f:%.1f(KO %.1f)'%(k/18,R[-1][0]-r[0]+prior(r[1]),r[1][7]) for k,r in enumerate(R[:-1])))
        if m=='boot':
            x=np.load('final.npy');rng=np.random.default_rng(7);J=[(x,T3,np.sort(rng.integers(0,n,n)),FO) for _ in range(54)];R=p.map(go,J,chunksize=1);B=np.array([np.r_[r[1],(lambda s:s/s.sum())(solve(vel(r[1]),T3,sel=j[2])[1])] for r,j in zip(R,J)]);np.save('boot.npy',B)
            for l,c in zip('dP ec es L KA KB g KO K3 P e T w sA sB sC'.split(),B.T):print(l,np.round(np.percentile(c,[16,50,84]),4).tolist())
        if m=='plant':
            for l,a in(('no third star',[(s,0.,'') for s in range(18)]),('with third star 4.4%',[(s,.04,'') for s in range(18,36)]),('no motion of the centre, third star 4.4%',[(s,.04,'noKO') for s in range(36,45)])):
                R=np.array(p.map(plant,a,chunksize=1));print(l,'gains',np.round(np.sort(R[:,0]),1).tolist());print('   share, KO, K3, KA, KB median',np.round(np.median(R[:,1:],0),3).tolist(),'scatter',np.round(np.std(R[:,1:],0),3).tolist())
