"""Second blind search, sturdier near gaps (written after the first one was swamped there): at each moment the weaker of the two dip strengths; one moment counts for 1,600 ppm at most; at least 3 dips, and every single one above 1.5 sigma. Controls: upside down, every sector shifted at random with the real dips cut out"""
import sys,pickle,numpy as np
from multiprocessing import Pool
from cfg import S as CF,N
import blind as Q
R=[r for r in pickle.load(open(f'd/scan_{N}.pkl','rb')) if r[1]=='mid']; B=1/48; PS=Q.PS[(Q.PS>8)&(Q.PS<60)]
def data(sign=1,cut=False,seed=None):
    D=[]; r=np.random.default_rng(seed)
    for s,_,cs,a,g,e,p,t,y in R:
        a,g=a*sign,g*sign; k=np.isfinite(a)&np.isfinite(g); d=np.where(a*g>0,np.sign(a)*np.minimum(abs(a),abs(g)),0)
        if cut:
            for x in CF['T0']+CF['P']*np.arange(-10,260): k&=abs(cs-x)>.35
        sg=np.maximum(1.4826*np.median(abs(d[k])),150); e=np.sqrt(sg**2+np.where(e[k]<2000,0,1e6)); d=np.minimum(d[k],1600); c=cs[k]
        if seed is not None: d=np.roll(d,r.integers(len(d)))
        D.append((c,d,e*np.ones(len(d))))
    return [np.concatenate(v) for v in zip(*D)]
def best(D,top=False):
    c,d,e=D; W=1/e**2; lo=d/e<1.5; out=np.zeros(len(PS))
    for i,P in enumerate(PS):
        m=int(P/B); j=((c%P)/P*m).astype(int).clip(0,m-1); n=np.bincount(j,minlength=m); z=np.bincount(j,d*W,m)/np.sqrt(np.maximum(np.bincount(j,W,m),1e-20)); z[(n<3)|(np.bincount(j,lo,m)>0)]=0; out[i]=z.max()
    if not top: return out.max()
    o=[]
    for i in np.argsort(-out):
        if all(abs(np.log(PS[i]/x[1]))>.004 for x in o): o.append((out[i],PS[i]))
        if len(o)==5: break
    return o
def ctl(k): return best(data(cut=True,seed=k))
if __name__=='__main__':
    with Pool(6) as p: z=np.array(p.map(ctl,range(60),chunksize=2))
    print('strongest:',' | '.join('%.1f sigma %.4f d'%x for x in best(data(),True))); print('upside down %.1f; real dips cut out %.1f; 60 shuffled copies: usual %.1f, highest %.1f'%(best(data(-1)),best(data(cut=True)),np.median(z),z.max()))
