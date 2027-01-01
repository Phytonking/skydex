"""Blind period search in ATLAS readings alone. Each season is fitted on its own (free shape), gains are added. Period here = half the orbit (two dips per orbit)."""
import sys,csv,numpy as np
A={'T05','T08','W68','M22'};B={'Ao':0,'o':0,'Ac':1,'c':1,'Aw':2,'w':2}
def load(n,keep=lambda r:r['stn'] in A and r['band'] in B,emax=.2):
    R=[r for r in csv.DictReader(open(f'd/obs_{n}.csv')) if keep(r) and (not r['err'] or float(r['err'])<emax)];g=lambda k:np.array([float(r[k]) for r in R])
    jd,m,r,d,al,lon=[g(k) for k in('jd','mag','r','delta','alpha','lon')];e=np.array([float(x['err'] or .08) for x in R]);b=np.array([x['band'] for x in R]);t=(jd-d*.0057755-2458000)*24;y=m-5*np.log10(r*d)
    s=np.cumsum(np.r_[0,np.diff(jd)>75]);return dict(t=t,y=y,e=np.hypot(e,.03),b=b,s=s,al=al,lon=lon,jd=jd)
def clean(o,nmin=40):
    """per season: band offsets, phase slope, slow trend; 4-sigma clip"""
    out=[]
    for k in np.unique(o['s']):
        i=o['s']==k
        if i.sum()<nmin:continue
        t,y,e,b,al=[o[q][i] for q in('t','y','e','b','al')];u,c=np.unique(b,return_inverse=True);M=np.column_stack([c==j for j in range(len(u))]+[al-al.mean(),np.log1p(al)-np.log1p(al).mean()]).astype(float);w=1/e;ok=np.ones(len(t),bool)
        for _ in range(4):p=np.linalg.lstsq(M[ok]*w[ok,None],y[ok]*w[ok],rcond=None)[0];r=y-M@p;s=1.4826*np.median(abs(r[ok]-np.median(r[ok])));ok=(r>-3.5*s)&(r<max(4.5*s,1.0))
        out.append((t[ok],r[ok],np.hypot(e[ok],.0),M[ok],al[ok],o['jd'][i][ok].mean()))
    return out
def power(S,F,nh=2):
    G=np.zeros(len(F));tot=0
    for t,r,e,M,al,_ in S:
        w=1/e;Q=np.linalg.qr(M*w[:,None])[0];y=r*w;y=y-Q@(Q.T@y);c0=y@y;tot+=c0;t=t-t.mean()
        for a in range(0,len(F),256):
            f=F[a:a+256];ph=2*np.pi*f[:,None]*t[None,:];X=np.stack([h(k*ph) for k in range(1,nh+1) for h in(np.cos,np.sin)],2)*w[None,:,None]
            X=X-np.einsum('ik,fkj->fij',Q,np.einsum('ik,fij->fkj',Q,X));N=np.einsum('fij,fik->fjk',X,X)+np.eye(2*nh)*1e-6;v=np.einsum('fij,i->fj',X,y);G[a:a+256]+=np.einsum('fj,fj->f',v,np.linalg.solve(N,v[:,:,None])[:,:,0])
    return G/tot,tot
def run(a):
    n,P=a;S=clean(load(n));
    if not S:return n,P,0
    N=sum(len(s[0]) for s in S);F=np.arange(1/60,1/2.,.15/5000);G,tot=power(S,F);o=np.argsort(-G);top=[]
    for i in o:
        if all(abs(F[i]-F[j])>.0012 for j in top):top.append(i)
        if len(top)==60:break
    def rank(f):return next((k+1 for k,j in enumerate(top) if abs(F[j]-f)<.0006),None)
    return n,P,N,len(S),[(round(1/F[j],3),round(G[j],3)) for j in top[:4]],'half orbit: rank',rank(2/P),'gain',round(G[abs(F-2/P)<.0004].max(),3),'orbit/1 rank',rank(1/P)
if __name__=='__main__':
    T=[(r['number'],float(r['orbit_h'])) for r in csv.DictReader(open('entry/pairs.csv')) if r['grade'] not in('possible','fair') or r['number']=='43540']+[('6562',31.19)]
    from multiprocessing import Pool
    with Pool(9) as p:
        for o in p.imap(run,T):print(*o,flush=True)
