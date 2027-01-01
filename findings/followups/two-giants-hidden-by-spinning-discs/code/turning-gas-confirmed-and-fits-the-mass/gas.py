"""Extra absorption in single visits: each spectrum against the star's own mean spectrum from outside eclipse (moved to its speed of that day). Speed of the extra lines, without calcium. Rule written before running:
in eclipse, a turning disc gives + before the middle and - after it; outside eclipse there is no extra absorption."""
import csv,sys,numpy as np,load as L,orb as O
from multiprocessing import Pool
LN=dict(HN=((8600.75,1.),(8682.66,.6),(8685.79,.6),(8688.54,.4)),H=((8600.75,1.),),N=((8682.66,1.),(8685.79,1.),(8688.54,.7)))   # vacuum: hydrogen Paschen 14, nitrogen I
WN=dict(HN=((8578,8624),(8677,8693)),H=((8578,8624),),N=((8677,8693),)); VG=np.arange(-200,201,4.); SG=(25.,40.,60.)
P=np.load('d/start.npy',allow_pickle=True).item()
def setup(s):
    D=O.prep(s); p=P[s,'noCa']; t,x,Y,E=D; v=p[0]*O.kep(t,O.PER[s],O.MID[s]+p[3],p[1],p[2]); A=np.array([O.shift(y,a) for y,a in zip(Y,v)]); S=np.array([O.shift(y,a) for y,a in zip(E,v)]); return t,x,v,A,S
def one(A,S,T,kind,v0):
    """extra lines at speed v (from the mass centre; v0 = star's speed that day): best speed, strength, gain in squares"""
    m=np.zeros(len(L.W),bool)
    for a,b in WN[kind]: m|=(L.W>a)&(L.W<b)
    w=1/S[m]; y=A[m]*w; c=np.linspace(-1,1,m.sum()); out=[]
    B0=np.c_[T[m],T[m]*c]*w[:,None]; r0=y-B0@np.linalg.lstsq(B0,y,rcond=None)[0]; c0=r0@r0
    for sg in SG:
        for v in VG:
            g=sum(h*np.exp(-.5*(((L.W/l-1)*L.C-(v-v0))/sg)**2) for l,h in LN[kind])[m]; X=np.c_[B0,-T[m]*g*w]; q=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@q; out.append((c0-r@r if q[2]>0 else 0,v,sg,q[2]/q[0]))
    return max(out),np.array([o[0] for o in out]).reshape(len(SG),-1).max(0)
def run(s,kind):
    t,x,v,A,S=setup(s); o=np.abs(x)>O.HALF[s]+3; R=[]
    for i in range(len(t)):
        k=o.copy(); k[i]=False; w=1/S[k]**2; T=(A[k]*w).sum(0)/w.sum(0); b,pr=one(A[i],S[i],T,kind,v[i]); near=pr>pr.max()-4; R.append((x[i],b[1],b[2],b[3],b[0],VG[near].min(),VG[near].max(),v[i]))
    return s,kind,np.array(R)
if __name__=='__main__':
    with Pool(6) as p: Q=p.starmap(run,[(s,k) for s in 'AB' for k in LN],chunksize=1)
    w=csv.writer(open('gas.csv','w'),lineterminator='\n'); w.writerow('star,lines,days,gas_speed,width,depth,gain,low,high,star_speed'.split(','))
    for s,k,R in Q:
        for r in R[np.argsort(R[:,0])]: w.writerow([s,k]+['%.3f'%q for q in r])
        i=np.abs(R[:,0])<O.HALF[s]; o=~i&(np.abs(R[:,0])>O.HALF[s]+3); print(s,k,'gain in eclipse: median %.0f (%.0f to %.0f); outside: median %.0f, highest %.0f'%(np.median(R[i,4]),R[i,4].min(),R[i,4].max(),np.median(R[o,4]),R[o,4].max()))
        if k=='HN':
            for r in R[np.argsort(R[:,0])]:
                if abs(r[0])<75: print('   day %+5.0f gas %+5.0f (%+.0f to %+.0f) width %.0f depth %.2f gain %.0f%s'%(r[0],r[1],r[5],r[6],r[2],r[3],r[4],'' if abs(r[0])<O.HALF[s] else '  (outside)'))
