"""Light curves (3 h) around given moments with trends fitted outside +-w days: python3 cand.py sector,time[,w] ..."""
import sys,glob,numpy as np,srch as S,dif2 as Q
def prof(s,E,w):
    s0,T,o=S.prep(glob.glob(f'd/tc_{s}/*.fits')[0]); k=np.abs(T-E)>w; z=[]
    for Y,A,ww,r,sd in o:
        ww=np.ones(len(T))
        for _ in range(6): c=np.linalg.lstsq((A*ww[:,None])[k],(Y*ww)[k],rcond=1e-6)[0]; q=Y-A@c; m=1.4826*np.median(np.abs(q[k])); ww=1/np.sqrt(1+(q/2/m)**2)
        z.append(q/Q.F0*100)
    return T,np.array(z),k
if __name__=='__main__':
    for a in sys.argv[1:]:
        v=a.split(','); s,E=int(v[0]),float(v[1]); w=float(v[2]) if len(v)>2 else 1.2; T,z,k=prof(s,E,w); q=np.abs(T-E)<max(2.5,w+.6); print('S%02d %.2f day %.1f, noise %.1f%% |'%(s,E,(E-9924.2)%143.3,1.4826*np.median(np.abs(z[0][k]))),' '.join('%.1f:%.0f'%(t,x) for t,x in zip(T[q],z[0][q])),'| other spots mean in window',np.round([z[j][~k].mean() for j in range(1,9)],0))
