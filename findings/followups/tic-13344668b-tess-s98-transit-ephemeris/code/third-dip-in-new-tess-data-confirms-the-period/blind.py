"""Blind test in sector 107. Rule written before the light at that time was looked at: a dip counts as the third one if (1) a search of the whole sector with a dip of 3.4 hours finds its strongest one within 3 sigma (4.3 min x 3 = 13 min, plus 15 min for our search step) of BJD 2461274.18208, and (2) its depth is within 3 sigma of 2.37%"""
import numpy as np
W=3.385/24
def dips(t,y,step=1/96.):
    """depth of a flat dip with rounded edges at each time, local straight-line sky, error from the scatter of one-hour means"""
    o=[]
    for c in np.arange(t[0]+.3,t[-1]-.3,step):
        x=t-c; k=np.abs(x)<.35; i=np.abs(x)<W/2*.85; u=k&(np.abs(x)>W/2*1.15)
        if i.sum()<5 or (u&(x<0)).sum()<8 or (u&(x>0)).sum()<8 or i.sum()<.6*W*.85/np.median(np.diff(t)): continue
        p=np.polyfit(x[u],y[u],2); r=y/np.polyval(p,x)-1; h=np.floor(x[u]*24).astype(int); m=np.array([r[u][h==j].mean() for j in np.unique(h) if (h==j).sum()>1]); o.append((c,-r[i].mean(),m.std(ddof=3)*np.sqrt(1/(W*.85*24)+1/8)))
    return np.array(o)
if __name__=='__main__':
    for s in (5,98,32,106,107,108,109):
        z=np.load(f'd/lc_{s}.npz'); 
        for ap in ('mid','small','large'):
            k=(z['q']==0); t,y=z['t'][k],z[ap][k]; y=y/np.median(y); sk=z['sky'][k]
            g=dips(t,y); n=g[:,1]/np.maximum(g[:,2],np.median(g[:,2])*.7); top=[]
            for i in np.argsort(-n):
                if all(abs(g[i,0]-x[0])>.3 for x in top): top.append((g[i,0],g[i,1]*100,n[i],np.interp(g[i,0],t,sk)))
                if len(top)==3: break
            print('S%d %-5s strongest dips:'%(s,ap),' | '.join('%.3f depth %.2f%% S/N %.1f sky %.0f'%x for x in top))
