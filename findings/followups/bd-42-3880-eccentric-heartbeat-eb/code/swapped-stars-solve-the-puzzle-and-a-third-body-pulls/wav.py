"""Fast waves (5 to 60 a day) of every sector, found outside the eclipses, taken out everywhere; cleaned light curves saved."""
import numpy as np,pickle
from multiprocessing import Pool
from lc import raw,SS,P,T0
def one(s):
    t,f,b=raw(s,2.5);f=f/np.median(f);e=(abs(((t-T0)/P+.5)%1-.5)>.014)&(abs(((t-T0)/P-.75797+.5)%1-.5)>.014)
    # slow part: straight pieces of 0.25 d through medians outside eclipses
    sl=np.ones(len(t));use=np.zeros(len(t),bool)
    for q in np.split(np.arange(len(t)),np.where(np.diff(t)>.2)[0]+1):
        if np.ptp(t[q])<1:continue
        k=q[e[q]];m=np.floor(t[k]/.3).astype(int);u=np.unique(m);sl[q]=np.interp(t[q],[t[k][m==x].mean() for x in u],[np.median(f[k][m==x]) for x in u]);use[k]=1
    y=f/sl-1;g=use&(abs(y)<6*1.48*np.median(abs(y[use])));T,Y=t[g],y[g]-y[g].mean();G=np.arange(5,60,.01);F=[];r=Y.copy();n=max(1,len(T)//3500);D=lambda x,F:np.concatenate([f_(2*np.pi*np.outer(x,F)) for f_ in(np.cos,np.sin)],1);tm=T.mean()
    for _ in range(25):
        a=np.abs(np.exp(-2j*np.pi*np.outer(G[::1],T[::n]-tm).astype(np.float32))@r[::n])
        F.append(G[a.argmax()]);c=np.linalg.lstsq(D(T-tm,F),Y,rcond=None)[0];r=Y-D(T-tm,F)@c
    return s,t,f-sl*(D(t-tm,F)@c),np.array(F),np.hypot(*c.reshape(2,-1)),Y.std(),r.std()
if __name__=='__main__':
    with Pool(4) as p:R=p.map(one,SS[1:],1)
    pickle.dump({r[0]:r[1:] for r in R},open('clean.pkl','wb'))
    for r in R:i=np.argsort(-r[4])[:8];print('sector %d scatter %.5f -> %.5f'%(r[0],r[5],r[6]),' '.join('%.2f:%.3f%%'%(r[3][j],100*r[4][j]) for j in i))
