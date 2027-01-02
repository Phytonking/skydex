"""Control: does a dark third star also fit Gaia together with WRONG eclipse times? Wrong times come from random outer orbits, scaled to the same misfit to a steady clock, or the true times turned upside down."""
from one import *
PP=(2700,3300,4000,5000,7000,10000)
def fitall(yt,n,it):return min((solve(P,1,yt,n,it)[0],P) for P in PP)
def trial(k):
    g=np.random.default_rng(abs(k))
    if k==-1:y=M[:,1]
    elif k==-2:y=-M[:,1]
    else:
        while True:
            P,e,T,w=np.exp(g.uniform(np.log(2000),np.log(10000))),g.uniform(0,.85),g.uniform(0,1),g.uniform(0,2*np.pi);X,Y=kepl(2*np.pi*(M[:,0]/P-T),e);y=X*np.sin(w)+Y*np.cos(w);c=tim(None,y)
            if c>1e-4:break
        y=y*(2867/c)**.5
        if np.ptp(y)>60:return trial(k+1000)
        y=y+g.normal(size=len(y))*M[:,2]*.9
    return (k,*fitall(y,3,750))
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]);J=([-1,-2] if a==0 else [])+list(range(a,b))
    with Pool(7) as p:
        for r in p.imap_unordered(trial,J,1):print('%d %.1f %d'%r,flush=True)
