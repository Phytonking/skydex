"""Blind search of 5-100 days in our own dip strengths; the same with every sector shifted at random; upside down; each half alone; the turning of the star"""
import pickle,numpy as np
from multiprocessing import Pool
R=[r for r in pickle.load(open('d/scan.pkl','rb')) if r[1]=='mid']; T0,P0=2166.9478,22.91796; B=1/48
S=[]
for s,_,cs,a,g,e,p,t,y in R: k=np.isfinite(g); sg=1.4826*np.nanmedian(np.abs(g-np.nanmedian(g))); S.append([s,cs[k],g[k],sg,np.isfinite(a)[k],a[k]])
def grid():
    o=[];P=5.
    while P<100: o.append(P); P+=P*P*.5*B/1650
    return np.array(o)
PS=grid()
def best(D,sign=1,full=False,Ps=PS):
    c=np.concatenate([d[1] for d in D]); g=np.concatenate([d[2] for d in D])*sign; s=np.concatenate([np.full(len(d[1]),d[3]) for d in D]); W=1/s**2; out=np.zeros((len(Ps),2))
    for i,P in enumerate(Ps):
        m=int(P/B); j=((c%P)/P*m).astype(int).clip(0,m-1); n=np.bincount(j,minlength=m); z=np.bincount(j,g*W,m)/np.sqrt(np.maximum(np.bincount(j,W,m),1e-20)); z[n<3]=-9; q=z.argmax(); out[i]=z[q],(q+.5)/m*P
    i=out[:,0].argmax(); return (out[i,0],Ps[i],out[i,1],out) if full else out[i,0]
def strength(D,P,T):
    a=b=n=0
    for s,c,g,sg,_,_ in D:
        for x in T+P*np.arange(np.ceil((c[0]-T)/P),np.floor((c[-1]-T)/P)+1):
            i=np.argmin(np.abs(c-x))
            if abs(c[i]-x)<B: a+=g[i]/sg**2; b+=1/sg**2; n+=1
    return (a/np.sqrt(b),a/b,n) if n else (0,0,0)
def shuffled(seed):
    r=np.random.default_rng(seed); D=[]
    for s,c,g,sg,_,_ in S: k=r.integers(len(g)); D.append([s,c,np.roll(g,k),sg])
    return best(D)
def nodip():
    D=[]
    for s,c,g,sg,_,_ in S:
        k=np.ones(len(c),bool)
        for x in T0+P0*np.arange(-60,80): k&=np.abs(c-x)>.35
        D.append([s,c[k],g[k],sg])
    return D
if __name__=='__main__':
    z,P,T,o=best(S,full=True); print('blind, all: strongest %.1f sigma at P %.4f d (%d periods tried)'%(z,P,len(PS))); I=np.argsort(-o[:,0]); top=[]
    for i in I:
        if all(abs(np.log(PS[i]/x[1]))>.003 for x in top): top.append((o[i,0],PS[i]))
        if len(top)==6: break
    print('   next peaks:',' | '.join('%.1f sigma %.3f d'%x for x in top)); print('upside down: %.1f sigma; with the dips cut out: %.1f sigma'%(best(S,-1),best(nodip())))
    for lab,D,E in (('2019-2020',[d for d in S if d[0]<30],[d for d in S if d[0]>30]),('2022-2024',[d for d in S if d[0]>30],[d for d in S if d[0]<30])):
        Q=PS[PS<40]; z,P,T,o=best(D,full=True,Ps=Q); near=Q[np.abs(Q-P0)<.15]; zn,Pn,Tn,_=best(D,full=True,Ps=near); print('%s alone: strongest %.1f sigma at %.3f d; near 22.92 d %.1f at %.3f d'%(lab,z,P,zn,Pn)); r=np.random.default_rng(1); f=[strength(E,P0,T0+x)[0] for x in r.uniform(.4,P0-.4,400)]; print('   at the clock of the entry the other half has %.1f sigma; highest at 400 other phases %.1f'%(strength(E,P0,T0)[0],max(f)))
    print('clock: strength against time offset (hours):',' '.join('%+.1f:%.1f'%(h,strength(S,P0,T0+h/24)[0]) for h in np.arange(-6,6.1,1)))
    print('turning of the star: strength at the dips moved by whole turns, per sector period 2.2-2.4 d')
    for n in (-4,-3,-2,-1,1,2,3,4):
        o=[strength(S,P0,T0+n*Pr)[0:3] for Pr in np.arange(2.2,2.41,.02)]; i=np.argmax([x[0] for x in o]); print('   %+d turns: at 2.297 d %.1f sigma (%.0f ppm, %d dips), best for any turn of 2.2-2.4 d %.1f'%(n,*strength(S,P0,T0+n*2.297),o[i][0]))
    print('half an orbit later: %.1f sigma, %.0f ppm, %d'%strength(S,P0,T0+P0/2)); print('periods P/2, P/3, P/4, P/5, extra moments only:',' '.join('%.1f'%(np.sum([0])+max(strength(S,P0,T0+P0*a/b)[0] for a in range(1,b))) for b in (2,3,4,5)),'| odd / even dips: %.0f / %.0f ppm'%(strength(S,2*P0,T0)[1],strength(S,2*P0,T0+P0)[1]))
