"""Controls of the timing test: (1) the wide orbit moved in time; (2) any period, size and phase free: does the clock pick Gaia's period? (3) surveys apart; (4) made-up times."""
from joint import *
import astro
T_=times();tt,l,er=T_
def tchi(d,l=l,A=None):
    B=[np.ones(len(tt)),tt/1000]+([] if A is None else A);B=np.array(B).T/er[:,None];q=(l-(0 if d is None else d))/er;c=np.linalg.lstsq(B,q,rcond=None)[0];return ((q-B@c)**2).sum(),c
def dl(x,inc,k=1.,dT=0.,P_=None):
    X,Z=kep(tt+1802.5-dT,P_ or x[0],x[1],x[2]);return k*x[3]/.625*np.sin(inc)*499.005/60*(X*np.sin(x[4])+Z*np.cos(x[4]))
if __name__=='__main__':
    inc=np.radians(25);x=astro.best(inc)[1];print('orbit from positions only, nothing from the times: chi2 of the times (13 free) with sign +: %.1f, sign -: %.1f, no orbit %.1f'%(tchi(dl(x,inc))[0],tchi(-dl(x,inc))[0],tchi(None)[0]))
    s=1 if tchi(dl(x,inc))[0]<tchi(-dl(x,inc))[0] else -1
    print('tilt free, orbit from positions only:',[(i,round(tchi(s*dl(astro.best(np.radians(i))[1],np.radians(i)))[0],1)) for i in(5,10,15,20,25,30,35,40,45)])
    print('orbit moved by a share of its period:',[(round(f,1),round(tchi(s*dl(x,inc,dT=f*x[0]))[0],1)) for f in np.arange(0,1,.1)])
    d=dl(x,inc);c0,c=tchi(None,A=[d]);print('size of the delay free: %.2f +- %.2f of the expected size (sign as above %d), chi2 %.1f'%(c[2]*s,1/np.sqrt((lambda M:1/np.linalg.inv(M.T@M)[2,2])(np.array([np.ones(len(tt)),tt/1000,d]).T/er[:,None])),s,c0) if False else 'size of the delay free: %.2f of the expected size, error %.2f, chi2 %.1f'%(c[2]*s,np.sqrt(np.linalg.inv((np.array([np.ones(len(tt)),tt/1000,d]).T/er[:,None]).T@(np.array([np.ones(len(tt)),tt/1000,d]).T/er[:,None]))[2,2]),c0))
    PP=np.arange(300,2600,10.);z=[tchi(None,A=[np.sin(2*np.pi*tt/p),np.cos(2*np.pi*tt/p)])[0] for p in PP];o=np.argsort(z)[:1];print('free round orbit: best period %.0f chi2 %.1f'%(PP[o[0]],z[o[0]]),'within 4 of best:',PP[np.array(z)<min(z)+4])
    for only in(['TESS'],['ZTF','Gaia']):
        k=np.array([any(r[0].startswith(q) for q in only) for r in pickle.load(open('times.pkl','rb'))]);f=lambda d:(lambda B,q:((q-B@np.linalg.lstsq(B,q,rcond=None)[0])**2).sum())(np.c_[np.ones(k.sum()),tt[k]/1000]/er[k,None],(l[k]-d[k])/er[k]);print(only,'points',k.sum(),'steady clock %.1f, orbit %.1f'%(f(0*d),f(s*d)))
    rng=np.random.default_rng(0);g=[]
    for i in(10,25,45,60,80):
        y=astro.best(np.radians(i))[1] if i<50 else x;D=s*dl(y,np.radians(i));q=[]
        for _ in range(200):
            L=D+rng.normal(0,er);q.append(tchi(s*dl(x,inc),l=L)[0]-tchi(None,l=L)[0])
        g.append((i,round(np.median(q)),round(min(q)),round(max(q))))
    print('made-up times for a true tilt: chi2(tilt 25) - chi2(steady), median, lowest, highest',g,'real %.0f'%(tchi(s*dl(x,inc))[0]-tchi(None)[0]))
