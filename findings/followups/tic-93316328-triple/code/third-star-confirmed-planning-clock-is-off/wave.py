"""Is the 422-day light delay in the ground data alone? Trial outer periods 60-1500 d over a free slow drift; then with TESS; then invented data."""
import sys,multiprocessing as mp,numpy as np,pandas as pd
from seas import *
def chunks(w=20):
    """clock off T0+P0*n in stretches of w days, per survey and filter"""
    o=[]
    for nm,(t,f,c),lo in(('V',asas('V'),130),('g',asas('g'),130),('z',ztf(),200),('G',gaia(),300)):
        nf=NF if nm!='G' else 8;B=blocks(t,60,lo);n=np.bincount(B);k=n[B]>=(40 if nm!='G' else 12);t,f,c,B=t[k],f[k],c[k],np.unique(B[k],return_inverse=True)[1]
        sh,co,r,g,d,sc=fit(t,f,c,B,lambda t:T0,nf=nf);q=np.floor(t/w)
        for v in np.unique(q):
            j=(q==v)&g;s2=(d[j]**2).sum()
            if s2==0 or sc/np.sqrt(s2)>4:continue
            o.append((nm,t[j].mean(),(sh[B[j]]*d[j]**2).sum()/s2+(d[j]*r[j]).sum()/s2,sc/np.sqrt(s2),j.sum()))
    return pd.DataFrame(o,columns='s,t,y,e,n'.split(','))
def tess(w=3):
    e=pd.read_csv('entry/events.csv');n=e.halfcycle/2;y=(e.t_mid_btjd-T0-P0*n)*1440;e['y']=y-np.where(e.secondary==1,np.median(y[e.secondary==1])-np.median(y[e.secondary==0]),0);o=[]
    for (s,q),g in e.groupby(['sector',np.floor(e.t_mid_btjd/w)]):o.append(('T',g.t_mid_btjd.mean(),g.y.mean(),max(.1,g.y.std()/np.sqrt(len(g))),len(g)))
    return pd.DataFrame(o,columns='s,t,y,e,n'.split(','))
def kep(t,P,e,tp):
    M=2*np.pi*((t-tp)/P);E=M+e*np.sin(M)
    for _ in range(25):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)     # in-plane coordinates / a
def base(D,deg):
    x=(D.t.to_numpy()-2300)/2200;A=[x**i for i in range(deg+1)]+[(D.s==s).to_numpy()*1. for s in np.unique(D.s)[1:]];return np.array(A).T
def rob(A,y,e,jit):
    w=1/np.hypot(e,jit);c=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];z=(y-A@c)*w;return (z*z).sum(),c
GE=[0,.2,.33,.5];PS=1/np.linspace(1/1500,1/60,420)
def best(D,y,P,deg,jit,es=GE):
    Q,_=np.linalg.qr(base(D,deg)/np.hypot(D.e,jit).to_numpy()[:,None]);w=1/np.hypot(D.e,jit).to_numpy();Y=y*w;Y=Y-Q@(Q.T@Y);b=(Y@Y,0,0);t=D.t.to_numpy()
    for e in es:
        for tp in (np.arange(0,1,1/16)*P+1000 if e else[1000]):
            X=np.array(kep(t,P,e,tp)).T*w[:,None];X=X-Q@(Q.T@X);G=X.T@X;v=X.T@Y;c=Y@Y-v@np.linalg.solve(G,v)
            if c<b[0]:b=(c,e,tp)
    return b,Y@Y
def scanP(a):D,y,deg,jit,es=a;r=[best(D,y,P,deg,jit,es)[0][0] for P in PS];return np.array(r)
if __name__=='__main__':
    G=chunks();T=tess();A=pd.concat([G,T],ignore_index=True);G.to_csv('c_chunks.csv',index=False,float_format='%.3f');T.to_csv('c_tess.csv',index=False,float_format='%.3f');print('ground stretches',len(G),'TESS',len(T))
    with mp.Pool(8) as po:
        for nm,D in(('ground',G),('TESS',T),('both',A)):
            for deg in((3,4,5,6) if nm!='TESS' else(2,)):
                j=0.
                if nm!='TESS':
                    f=lambda j:best(D,D.y.to_numpy(),422.5,deg,j,[.33])[0][0]-len(D)+deg+5
                    lo,hi=0,3.
                    for _ in range(25):
                        m=(lo+hi)/2
                        if f(m)>0:lo=m
                        else:hi=m
                    j=lo
                z=np.concatenate(po.map(scanP,[(D,D.y.to_numpy(),deg,j,GE)]));c0=best(D,D.y.to_numpy(),422.5,deg,j,[0])[1];i=z.argmin();at={p:min(z[abs(PS-p)<p*.02]) for p in(422,200,132)}
                o=np.argsort(z);far=[k for k in o if abs(PS[k]-PS[i])>.1*PS[i]][0]
                print('%s drift order %d extra scatter %.2f: no wave %.1f | best P %.1f d %.1f | next %.1f d %.1f | at 422: %.1f 200: %.1f 132: %.1f'%(nm,deg,j,c0,PS[i],z[i],PS[far],z[far],at[422],at[200],at[132]),flush=True)
                if nm!='TESS' and deg==5:pd.DataFrame(dict(P=PS,chi2=z)).to_csv(f'c_scan_{nm}.csv',index=False,float_format='%.3f')
