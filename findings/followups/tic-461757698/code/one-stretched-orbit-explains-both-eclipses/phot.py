"""TIC 461757698: sizes, tilt and orbit shape from eclipses in TESS (own light), Gaia G and ASAS-SN (entry table)."""
import csv,numpy as np,lc as L
from scipy.optimize import least_squares
from multiprocessing import Pool
Q=L.S['a']; mad=L.mad; NM=['tA','P','r1','r2','cosi','ecosw','esinw','F0','JT','JG','JV','f12','f38','f65','f102','f103']; U=.5
z=np.load('d/lc_a.npz'); D=[]; x=np.load('d/s12.npz'); D.append(('T12',x['t'],x['y'],np.sqrt(x['e']**2+4.**2),8))
for s,c,h in ((38,'A',.45),(65,'A',.45),(102,'A',.45),(103,'B',.9)):
    k=(z['s']==s)&(np.abs(L.ph(z['t'],Q['A']+(Q['O'] if c=='B' else 0),Q['P']))<h); D.append(('T%d'%s,z['t'][k],z['y'][k],np.full(k.sum(),max(z['e'][k][0],2.)),8))
v=np.array([(float(r['g_obs_time'])-1802.5,float(r['g_flux'])) for r in csv.DictReader(open(f"d/EPOCH_PHOTOMETRY_{Q['gid']}.csv")) if r['g_flux'] not in('','NaN','null')]).T; v=v[:,np.isfinite(v[1])]; v[1]/=np.median(v[1]); D.append(('Gaia',v[0],v[1]-1,np.full(len(v[0]),max(mad(v[1]),.003)),9))
w=np.array([(float(r['t'])-1802.5,float(r['flux'])) for r in csv.DictReader(open('entry/461757698/ground.csv'))]).T; D.append(('ASAS-SN',w[0],w[1]/np.median(w[1])-1,np.full(len(w[0]),mad(w[1])),10))
def overlap(d,a,b):
    d=np.maximum(d,1e-9); lo=min(a,b); o=np.where(d<=abs(a-b),np.pi*lo**2,0.); k=(d<a+b)&(d>abs(a-b)); x=d[k]; p=np.arccos(np.clip((x*x+a*a-b*b)/(2*x*a),-1,1)); q=np.arccos(np.clip((x*x+b*b-a*a)/(2*x*b),-1,1)); o[k]=a*a*p+b*b*q-.5*np.sqrt(np.maximum((-x+a+b)*(x+a-b)*(x-a+b)*(x+a+b),0)); return o
RR=np.linspace(0,1,15)
def hidden(d,a,b):
    o=np.zeros(len(d)); pr=np.zeros(len(d)); tot=0
    for lo,hi in zip(RR[:-1],RR[1:]): i=1-U*(1-np.sqrt(1-((lo+hi)/2)**2)); c=overlap(d,a*hi,b); o+=i*(c-pr); pr=c; tot+=i*np.pi*a*a*(hi*hi-lo*lo)
    return o/tot
def geom(p,t):
    e=np.hypot(p[5],p[6]); w=np.arctan2(p[6],p[5]); nu=np.pi/2-w; Ea=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2)); M=Ea-e*np.sin(Ea)+2*np.pi*(t-p[0])/p[1]; M=(M+np.pi)%(2*np.pi)-np.pi; A=M+e*np.sin(M)
    for _ in range(9): A=A-(A-e*np.sin(A)-M)/(1-e*np.cos(A))
    v=2*np.arctan2(np.sqrt(1+e)*np.sin(A/2),np.sqrt(1-e)*np.cos(A/2)); s=np.sin(v+w); return (1-e*np.cos(A))*np.sqrt(np.maximum(1-s*s*(1-p[4]**2),0)),s,np.cos(v+w)+e*np.cos(w)
def lost(p,t,J):
    """star 1 is hidden at tA (s>0)"""
    d,s,_=geom(p,t); o=np.zeros(len(t)); k=d<p[2]+p[3]; l1=p[2]**2/(p[2]**2+J*p[3]**2); a=k&(s>0); b=k&(s<=0); o[a]=l1*hidden(d[a],p[2],p[3]); o[b]=(1-l1)*hidden(d[b],p[3],p[2]); return o
FA=[1.,1.,1.,1.,1.,1.]
def res(p):
    o=[]; k=0
    for n,t,y,e,j in D:
        f=1.
        if n[0]=='T': f=p[7]*p[11+k]; k+=1
        r=y+lost(p,t,p[j])*f; w=1/(1+(r/e/3)**2); r=r-(0 if n=='T12' else (r*w).sum()/w.sum()); o.append(r/e)
    return np.concatenate(o+[(p[11:]-1)/.03])
X0=np.array([3080.8785,33.0528,.03,.03,.01,-.13,.55,800.,1,1,1,1,1,1,1,1]); XS=np.array([.003,2e-4,.002,.002,.003,.005,.02,40,.05,.05,.05]+[.02]*5); LO=np.array([3080,33.0,.003,.003,0,-.9,-.9,300,.05,.05,.05]+[.8]*5); HI=np.array([3082,33.1,.15,.15,.15,.9,.9,4000,9,9,9]+[1.2]*5)
def fit(p,idx=None,n=80):
    f=(lambda q:res(q)) if idx is None else (lambda q:res(q)[idx])
    try: s=least_squares(f,np.clip(p,LO+1e-7,HI-1e-7),bounds=(LO,HI),x_scale=XS,loss='cauchy',f_scale=3,max_nfev=n); return 2*s.cost,s.x
    except Exception: return 9e9,p
def st(s): r=np.random.default_rng(s); p=X0.copy(); p[2:4]=r.uniform(.012,.05,2); p[4]=r.uniform(0,.04); p[5]=r.uniform(-.2,-.05)*(1 if s%4 else -1); p[6]=r.uniform(.3,.7); p[7]=r.uniform(600,1200); p[8:11]=r.uniform(.4,1.8); return fit(p)
def show(p): e=np.hypot(p[5],p[6]); return 'e %.4f w %.1f r1+r2 %.5f r2/r1 %.3f incl %.2f light2/light1 T %.3f G %.3f V %.3f'%(e,np.degrees(np.arctan2(p[6],p[5])),p[2]+p[3],p[3]/p[2],np.degrees(np.arccos(p[4])),*(p[8:11]*(p[3]/p[2])**2))
if __name__=='__main__':
    print([(d[0],len(d[1]),round(float(np.median(d[3])),4)) for d in D])
    with Pool(9) as pl: R=sorted(pl.map(st,range(36),chunksize=1),key=lambda v:v[0])
    seen=[]
    for c,p in R:
        if any(abs(c-x)<.5 for x in seen): continue
        seen.append(c); print('%.1f'%c,show(p),'|',' '.join('%s=%.6g'%v for v in zip(NM,p)))
        if len(seen)==9: break
    p=R[0][1]; np.save('d/phot.npy',np.array([np.r_[c,q] for c,q in R if c<R[0][0]+30])); r=res(p); i=0
    for d in D: q=r[i:i+len(d[1])]; i+=len(d[1]); m=lost(p,d[1],p[d[4]])>.01; print('  ',d[0],'in eclipse %d, rms/err there %.2f, outside %.2f'%(m.sum(),np.sqrt(np.median(q[m]**2)*2.2) if m.any() else 0,np.sqrt(np.median(q[~m]**2)*2.2)),' '.join('%.1f'%x for x in (q[m] if len(q)<90 else [])))
