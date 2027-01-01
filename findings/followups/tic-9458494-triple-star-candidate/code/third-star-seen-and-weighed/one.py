"""One star (6-day swing AND its own 402-day motion) against two stars: real spectra and made-up ones without a third star."""
import two,numpy as np
from two import *
from boot import ft,b,Ts
def single(k):
    T=[tpl('F7',20)] if k else [Ts[0]];m=1e9
    for ph in(0,.25,.5,.75):
        r=least_squares(lambda z:res([z[0]-z[1]*S1+z[2]*np.cos(2*np.pi*(t/402.47-z[3]))],T)[0],[16,10,3,ph],x_scale=[2,2,2,.05],diff_step=1e-3,max_nfev=25);m=min(m,2*r.cost)
    return m
def pl(s):
    r=np.random.default_rng(900+s);B=two.D;X=tpl('G2',12);N=[];v=b[0]-10*S1+3*np.cos(2*np.pi*(t/402.47-.1))
    if s:
        for j,(lw,W,Q,q) in enumerate(B):u=np.interp(lw-v[j]/C,*X)*W+r.normal(size=len(lw))*.87;N.append((lw,W,Q,u-Q@(Q.T@u)))
        two.D=N
    c=min(ft(np.r_[b[0],k,b[2:]])[0] for k in(8,20));o=min(single(0),single(1));two.D=B;return o-c
if __name__=='__main__':
    with Pool(9) as p:R=p.map(pl,range(0,19),chunksize=1)
    print('gain of two stars over one moving star: real %.0f; 18 made-up sets with one star: %s'%(R[0],sorted(np.round(R[1:]).astype(int))))
    # speed of each star in each spectrum, the other star held
    va,vc=vel(b);Y=[];a=res([va,vc],Ts)[1];g=np.arange(-45,45.1,1.5)
    for j in range(len(D)):
        for w in(0,1):
            z=[]
            for x in g:v=[va.copy(),vc.copy()];v[w][j]+=x;lw,W,Q,q=D[j];U=sum(a[i]*np.interp(lw-v[i][j]/C,*Ts[i]) for i in(0,1))*W;U-=Q@(Q.T@U);z.append(((q-U)**2).sum())
            k=int(np.argmin(z));
            if 0<k<len(g)-1:c=np.polyfit(g[k-1:k+2],z[k-1:k+2],2);x=-c[1]/2/c[0];Y.append((w,(t[j]/402.47)%1,x+(va[j]+b[1]*S1[j] if w==0 else vc[j]),(.76/c[0])**.5))
    Y=np.array(Y);h=np.linspace(0,1,101);W_=kep(h*402.47,402.47,np.hypot(b[4],b[5]),np.arctan2(b[5],b[4]),b[6]*402.47)
    for w,n in((0,'A'),(1,'C')):
        y=Y[(Y[:,0]==w)&(Y[:,3]<9)];o=[]
        for i in range(10):m=(y[:,1]*10).astype(int)==i;e=y[m,3]**-2.;o+=[(np.average(y[m,1],weights=e),np.average(y[m,2],weights=e))] if m.sum() else []
        np.savetxt(f'c_{n}.csv',o,delimiter=',',header='turn,speed',comments='',fmt='%.3f');np.savetxt(f'c_{n}line.csv',np.c_[h,b[0]+(b[2] if w==0 else -b[3])*W_],delimiter=',',header='turn,speed',comments='',fmt='%.3f');print(n,np.round(o,2).tolist())
