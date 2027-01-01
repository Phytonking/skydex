import sys,fine;from fine import *
Q0=np.load('best.npy')
def sub(idx,K1=33.6,orb=OR,DD=None):
    d=DD or D;return F3([d[i] for i in idx],t[idx],K1,orb=orb)
def ev(q,F,tt,na='G2',nb='G2',ba=12,bb=12,full=False):
    P,Ka,Kb,T,h,k,K2,g=q;e=np.hypot(h,k)
    if e>.8:return 1e6
    a,b=inner(P,e,np.arctan2(k,h),T,Ka,Kb,tt);c=-K2*F.w+g+GAM;f,ef,x=F.two(c+a,c+b,tpl(na,ba),tpl(nb,bb));return (f,ef,x) if full else -x
def go(F,tt,q=Q0,n=450,**k):
    s=np.vstack([q]+[q+np.eye(8)[i]*d for i,d in enumerate([.001,3,3,.08,.03,.03,3,3])]);r=minimize(lambda z:ev(z,F,tt,**k),q,method='Nelder-Mead',options=dict(initial_simplex=s,maxfev=n,xatol=1e-4,fatol=.05));return r.x,ev(r.x,F,tt,full=True,**k)
def job(a):
    kind,v=a;al=np.arange(len(t))
    if kind=='K1':F=sub(al,v);q,r=go(F,t);return kind,v,q,r,F.c0/SC-r[2]
    if kind=='orb':F=sub(al,33.6,dict(OR,**v));q,r=go(F,t);return kind,v,q,r,F.c0/SC-r[2]
    if kind=='tpl':F=sub(al);q,r=go(F,t,**v);return kind,v,q,r,F.c0/SC-r[2]
    if kind=='half':i=al[v::2] if v<2 else (al[:17] if v==2 else al[17:]);F=sub(i);q,r=go(F,t[i]);return kind,v,q,r,0
    if kind=='mc':
        rng=np.random.default_rng(v);F=sub(al);f,_,x=ev(Q0,F,t,full=True);P,Ka,Kb,T,h,k,K2,g=Q0;ia,ib=inner(P,np.hypot(h,k),np.arctan2(k,h),T,Ka,Kb,t);c=-K2*F.w+g+GAM;L=tpl('G2',12);DD=[]
        # free spectrum of the pulsating star for this solution
        yb=np.zeros(NG)
        for j,(X,Qz,W,q_,lw) in enumerate(F.P):u=(f[0]*np.interp(lw-(c+ia)[j]/C,*L)+f[1]*np.interp(lw-(c+ib)[j]/C,*L))*W;yb+=X.T@(q_-(u-Qz@(Qz.T@u)))
        A=cho_solve(F.L,yb)
        for j,(tt,lw,y,e) in enumerate(D):
            i,fr,ok=rows(lw,33.6*F.w[j]);DD.append((tt,lw,1+A[i]*(1-fr)+A[i+1]*fr+f[0]*np.interp(lw-(c+ia)[j]/C,*L)+f[1]*np.interp(lw-(c+ib)[j]/C,*L)+e*SC**.5*rng.standard_normal(len(e)),e))
        F=sub(al,rng.normal(33.6,.7),OR,DD);q,r=go(F,t,n=400);return kind,v,q,r,0
if __name__=='__main__':
    from multiprocessing import Pool
    S={'a':[('K1',k) for k in(20.,24.,28.,31.,33.6,36.,39.,43.)]+[('orb',dict(e=.5)),('orb',dict(e=.58,w=np.radians(33))),('orb',dict(T=-30)),('orb',dict(T=-33.)),('orb',dict(w=np.radians(40)))]+[('half',i) for i in range(4)],
       'b':[('tpl',dict(na=a,nb=b,ba=x,bb=y)) for a,b,x,y in(('F9','G8',12,12),('F9','K3',12,12),('F7','G8',12,12),('F7','K3',12,12),('G2','K3',12,12),('F9','G8',4,4),('F9','G8',20,12),('F9','G8',30,20),('F5','G8',20,12))],'c':[('mc',s) for s in range(27)]}[sys.argv[1]]
    with Pool(9) as p:
        for k,v,q,(f,ef,x),c in p.imap(job,S,chunksize=1):print(k,v,'| P %.4f Ka %.1f Kb %.1f T %.2f e %.3f K2 %.1f g %.1f | shares %.3f %.3f | gain %.0f chi2 %.0f'%(q[0],q[1],q[2],q[3],np.hypot(q[4],q[5]),q[6],q[7],*f,x,c),flush=True)
