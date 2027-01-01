"""Own speeds and activity: beats, colours, links"""
import csv,sys,numpy as np,spd as S
from multiprocessing import Pool
from scipy.stats import spearmanr
C={r['dp_id']:r for r in csv.DictReader(open('ca.csv'))}; R=[r for r in csv.DictReader(open('entry/spectra.csv')) if r['usable']=='1']; O=list(csv.DictReader(open('own.csv'))); o=lambda k:np.array([float(r[k]) for r in O]); Ca=np.array([float(C[r['file']]['S']) for r in R]); Ha=np.array([float(C[r['file']]['Ha']) for r in R]); t=S.t; f=np.arange(1/60,.98,1/3000.); g=S.season(); I=np.c_[g==0,g==1].astype(float)
def L(y,e,X,s0=None): S.e=e; return S.lnL(y,X)
def gram(a): y,e,B=a; L0=L(y,e,B)[0]; return np.array([L(y,e,np.c_[B,S.cs(1/x)])[0]-L0 for x in f])
def tops(A,n=6):
    o=[]
    for i in np.argsort(A)[::-1]:
        if all(abs(f[i]-x)>.004 for x,_ in o): o.append((f[i],A[i]))
        if len(o)==n: break
    return ' '.join('%.3f d (+%.1f)'%(1/x,a) for x,a in o)
if __name__=='__main__':
    v,e=o('v'),o('e'); N=lambda y:(y-np.median(y))/y.std()*5; E=np.full(len(t),.5); P1=S.cs(S.P1); q=np.abs(Ca-np.median(Ca))<6*1.4826*np.median(np.abs(Ca-np.median(Ca))); print('calcium points used',q.sum())
    two=np.c_[I,P1,S.cs(10.86)]
    J=[('own speed, no planet',v,e,I),('own speed, inner planet out',v,e,np.c_[I,P1]),('own speed, both out',v,e,two),('calcium',N(np.clip(Ca,np.median(Ca)-.03,np.median(Ca)+.03)),E,I),('H alpha',N(Ha),E,I),('line width',N(S.w),E,I),('bisector',N(S.b),E,I)]
    with Pool(7) as p: A=p.map(gram,[j[1:] for j in J],chunksize=1)
    for j,a in zip(J,A): print('%-28s'%j[0],tops(a),'| near 10.86: +%.1f, near 21.7: +%.1f'%(a[np.abs(1/f-10.86)<.15].max(),a[np.abs(1/f-21.7)<.6].max()))
    for a,b,nm in (('blue','eb','blue'),('mid','em','middle'),('red','er','red')):
        l,s,z=L(o(a),o(b),two); W=1/(o(b)**2+s*s); c=np.sqrt(np.diag(np.linalg.inv((two*W[:,None]).T@two))); print('%-7s inner K %.2f +- %.2f, 10.86 d K %.2f +- %.2f'%(nm,np.hypot(*z[2:4]),c[2],np.hypot(*z[4:6]),c[4]))
    l,s,z=L(v,e,two); print('own speeds: inner K %.2f, 10.86 d K %.2f, extra noise %.2f'%(np.hypot(*z[2:4]),np.hypot(*z[4:6]),s)); r1=v-np.c_[I,P1]@L(v,e,np.c_[I,P1])[2]; r2=v-two@z
    for n,y in (('calcium',Ca),('H alpha',Ha),('width',S.w),('bisector',S.b)): a,b=spearmanr(r1[q],y[q]),spearmanr(r2[q],y[q]); print('  %s with the speed: inner planet out r %.2f p %.3f; both out r %.2f p %.3f'%(n,a[0],a[1],b[0],b[1]))
    g1=np.arange(10.6,11.15,.002); a=np.array([L(v,e,np.c_[I,P1,S.cs(x)])[0] for x in g1]); k=a>a.max()-.5; print('period %.3f (%.3f to %.3f)'%(g1[a.argmax()],g1[k].min(),g1[k].max()))
