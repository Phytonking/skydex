"""Do positions and eclipse times ask for the same size of orbit? k = size on the sky / size in the eclipse times, held at fixed values (1 = they agree, third star dark). Same again with the wandering clocks of neighbour pairs put in place of the true eclipse times."""
from long import *
import long as LG
PS=(2000,2400,2700,3000,3500,4200,5500)
def sol(P,k,yt=None,n=5):
    st=sorted([s[:6] for s in starts(P)],key=lambda s:parts(s+[k],P,None,yt))[:n];b=None
    f=lambda x:1e9 if not(0<=x[0]<.9 and abs(x[3])<1 and x[5]>0) else parts(np.r_[x,k],P,None,yt)
    for s in st:
        s=np.array(s)
        for _ in range(2):r=minimize(f,s,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([s,s+np.diag([.1,.06,.4,.1,.15,s[5]*.2])]),maxiter=900,adaptive=True));s=r.x
        if b is None or r.fun<b.fun:b=r
    return b.fun
def job(a):
    P,k,who=a;yt=None
    if who:
        o=[o for n,r,o in pickle.load(open('times.pkl','rb')) if n==who and r==2.][0];T,PP,E=o;x=np.array([(T+r[1]*PP,r[2]*1440,r[0]) for r in E[0]]);ss=sorted({int(v) for v in x[:,2]});m={s:x[x[:,2]==s].mean(0)[:2] for s in ss};yt=np.interp(L[:,0],[m[s][0] for s in ss],[m[s][1] for s in ss])
    return P,k,who,sol(P,k,yt)
if __name__=='__main__':
    K=(.1,.2,.35,.5,.7,1,1.4,2,3,5,-1);J=[(P,k,None) for k in K for P in PS]+[(P,1,w) for w in('c3','c6','c8','c0','c4') for P in PS]
    with Pool(5) as p:R=list(p.imap(job,J,1))
    for k in K:
        q=[r for r in R if r[1]==k and r[2] is None];b=min(q,key=lambda r:r[3]);print('k %5.2f best total %.1f at %d d'%(k,b[3],b[0]),flush=True)
    for w in('c3','c6','c8','c0','c4'):
        b=min([r for r in R if r[2]==w],key=lambda r:r[3]);print('clock of',w,'instead: best total %.1f at %d d'%(b[3],b[0]))
