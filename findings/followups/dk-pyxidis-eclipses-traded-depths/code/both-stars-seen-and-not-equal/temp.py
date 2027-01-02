"""DK Pyxidis with real B-star templates for both stars: each broadened by its own turning, strengths free, orbit by swings. No free spectrum."""
from dk import *
VV=np.arange(-420,421,10.)
def broad(s,b,st=9.):
    n=max(int(b/st)+1,1);v=np.arange(-n,n+1)*st;x=np.clip(1-(v/b)**2,0,1);k=np.sqrt(x)+.15*np.pi*x;k/=k.sum();return np.convolve(np.pad(s,n,mode='edge'),k,'valid')
def grid(D,T,b):
    g,s=np.load(f'btpl_{T}.npy');k=np.isfinite(s);g,s=g[k],broad(s[k],b)-1 if b else s[k]-1;o=[]
    for lw,W,Q,q in D:U=np.array([np.interp(lw-v/C,g,s) for v in VV])*W;o.append(U-(U@Q)@Q.T)
    return o
def pack(D,G):
    n=max(len(d[0]) for d in D);Z=np.zeros((len(D),len(VV),n))
    for j,u in enumerate(G):Z[j,:,:u.shape[1]]=u
    return Z
def qpack(D):
    n=max(len(d[0]) for d in D);z=np.zeros((len(D),n))
    for j,d in enumerate(D):z[j,:len(d[3])]=d[3]
    return z
def at(Z,v):x=np.clip((v-VV[0])/10,0,len(VV)-1.001);i=x.astype(int);f=(x-i)[:,None];k=np.arange(len(v));return (1-f)*Z[k,i]+f*Z[k,i+1]
def ch(ZA,ZB,q,va,vb,wt=None,amp=False):
    a,b=at(ZA,va),at(ZB,vb);w=np.ones(len(q)) if wt is None else wt;S=lambda x,y:(w*(x*y).sum(1)).sum();M=np.array([[S(a,a),S(a,b)],[S(a,b),S(b,b)]]);r=np.array([S(a,q),S(b,q)]);z=np.linalg.solve(M,r)
    if z.min()<0:
        z=np.array([max(r[0]/M[0,0],0),0]) if r[0]**2/M[0,0]>r[1]**2/M[1,1] else np.array([0,max(r[1]/M[1,1],0)])
    c=S(q,q)-2*z@r+z@M@z;return (c,z) if amp else c
def tfit(ZA,ZB,q,t,x0,free=False,wt=None):
    """x = KA, KB, gA, gB (, h, k, dt)"""
    h0=[ECC*np.cos(WY),ECC*np.sin(WY),0.];S0=shape(t,*h0)
    def f(x):
        if free:
            if np.hypot(x[4],x[5])>.9:return 1e9
            S=shape(t,*x[4:7])
        else:S=S0
        return ch(ZA,ZB,q,x[2]+x[0]*S,x[3]-x[1]*S,wt)
    x0=np.r_[x0[:4],h0] if free and len(x0)==4 else np.array(x0,float);st=[20,20,15,15,.04,.04,.04][:len(x0)];r=minimize(f,x0,method='Nelder-Mead',options=dict(initial_simplex=np.array([x0]+[x0+np.eye(len(x0))[i]*s for i,s in enumerate(st)]),xatol=2e-3,fatol=.02,maxiter=900));return r.x,r.fun
if __name__=='__main__':
    t,D=load();q=qpack(D);TT=[1,2,3,4,5];BB=[40,110,160,220];N=[(T,b) for T in TT for b in BB]
    def g(a):return pack(D,grid(D,*a)).astype(np.float32)
    with Pool(8) as p:Z=p.map(g,N,1)
    def job(a):
        i,j=a;best=min((tfit(Z[i],Z[j],q,t,[x,y,10,10]) for x,y in((100,150),(155,130))),key=lambda r:r[1]);return N[i],N[j],best[0],best[1],ch(Z[i],Z[j],q,best[0][2]+best[0][0]*shape(t,ECC*np.cos(WY),ECC*np.sin(WY)),best[0][3]-best[0][1]*shape(t,ECC*np.cos(WY),ECC*np.sin(WY)),None,True)[1]
    with Pool(9) as p:R=p.map(job,[(i,j) for i in range(len(N)) for j in range(len(N)) if N[i][0]==N[j][0] or (N[i][0],N[j][0]) in((4,5),(5,4),(1,4),(4,1))],2)
    R.sort(key=lambda r:r[3])
    for a,b,x,c,z in R[:30]:print('A template %d width %d | B template %d width %d | KA %.0f KB %.0f means %.0f %.0f strength A %.2f B %.2f chi2 %.0f'%(*a,*b,*x,*z,c))
    for T in TT:r=[r for r in R if r[0][0]==r[1][0]==T][0];print('same template',T,r[0],r[1],r[2].round(0),r[4].round(2),round(r[3]))
