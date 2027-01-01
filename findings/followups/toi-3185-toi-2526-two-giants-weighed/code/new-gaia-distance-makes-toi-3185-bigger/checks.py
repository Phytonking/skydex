"""Both stars: odd and even dips, sector times, mid-orbit, empty places, place of the lost light; for TOI-2526 also the 0.888-day copy"""
import glob,numpy as np,fit as F,lc as L
from cfg import C as Q,S as NS
K,B,RH,P,T=((.0711,.896,.1446,3.560120,2355.30253) if NS=='3185' else (.0794,.33,.397,8.011399,2381.86952)); T0=F.T00
def size(S,T=T):
    """depth of a dip of fixed shape, in units of our best size squared; free trend for each dip"""
    a=b=0.
    for g in S:
        x=g['t']-T-g['n']*P; d=F.dip(x,K,B,RH,*F.U,max(600,F.EXP[g['s']])); Y=np.linalg.lstsq(g['X'],np.c_[g['y'],-d],rcond=None)[0]; r=np.c_[g['y'],-d]-g['X']@Y; a+=(r[:,0]*r[:,1]).sum()/g['sd']**2; b+=(r[:,1]**2).sum()/g['sd']**2
    return a/b*K*K*1e6,K*K*1e6/np.sqrt(b)
S=F.segs('small'); e=np.array([size([g]) for g in S]); n=np.array([g['n'] for g in S]); w=1/e[:,1]**2; m=(e[:,0]*w).sum()/w.sum(); print(NS,'single dips: chi2 %.1f for %d, size^2 %.0f ppm'%(((e[:,0]-m)**2*w).sum(),len(n)-1,m))
a,b=[((e[k,0]*w[k]).sum()/w[k].sum(),1/np.sqrt(w[k].sum())) for k in (n%2==0,n%2==1)]; print('even %.0f +- %.0f (%d), odd %.0f +- %.0f (%d), difference %.0f +- %.0f'%(*a,(n%2==0).sum(),*b,(n%2==1).sum(),a[0]-b[0],np.hypot(a[1],b[1])))
o=[]
for s in F.EXP:
    gs=[g for g in S if g['s']==s]; x=np.linspace(-.02,.02,41); c=np.array([F.chi(gs,T+d,P,K,B,RH,*F.U) for d in x]); i=int(np.clip(c.argmin(),4,36)); q=np.polyfit(x[i-4:i+5],c[i-4:i+5],2); o.append((np.mean([g['n'] for g in gs]),-q[1]/2/q[0]*1440,1440/np.sqrt(q[0]),s))
o=np.array(o); X=np.c_[np.ones(len(o)),o[:,0]]; W=1/o[:,2]; z=np.linalg.lstsq(X*W[:,None],o[:,1]*W,rcond=None)[0]; print('sector times against our clock (min):',' '.join('s%d %.1f+-%.1f'%(r[3],r[1],r[2]) for r in o),'| chi2 %.1f for %d'%((((o[:,1]-X@z)*W)**2).sum(),len(o)-2))
def at(f): F.T00=T0+F.P0*f; s=F.segs('small'); r=size(s,T+F.P0*f) if len(s) else (np.nan,np.nan); F.T00=T0; return r
print('mid-orbit size^2 %.0f +- %.0f ppm'%at(.5)); fr=np.r_[.17:.4:6j,.6:.83:6j]; E=np.array([at(f) for f in fr]); print('12 empty places: mean %.0f scatter %.0f error %.0f'%(E[:,0].mean(),E[:,0].std(ddof=1),E[:,1].mean()))
if NS=='2526':
    c=[at(i*.888/8.011399) for i in range(1,9)]; print('at the 8 other times of a 0.888-day orbit:',' '.join('%.0f+-%.0f'%x for x in c))
a=[]
for f in sorted(x for x in glob.glob(f'd/tc_{NS}_*/*.fits') if 'tc_2526_12/' not in x):
    s,t,_,bg,C,rr,dt=L.load(f); N=np.round((t-T)/P).astype(int); x=t-T-N*P; M=np.median(C,0); w=rr<=2; yy,xx=np.mgrid[:11,:11]; ce=lambda q:np.array([(q*xx)[w].sum(),(q*yy)[w].sum()])/q[w].sum(); h=Q['mask']; d=np.zeros((11,11)); m=0
    for i in np.unique(N):
        i1=(N==i)&(np.abs(x)<h*.55); u=(N==i)&(np.abs(x)>h)&(np.abs(x)<2.2*h)
        if i1.sum()<2 or min((u&(x<0)).sum(),(u&(x>0)).sum())<2: continue
        d+=(C[u&(x<0)].mean(0)+C[u&(x>0)].mean(0))/2-C[i1].mean(0); m+=1
    if m: a.append((ce(d)-ce(M))*21)
a=np.array(a); print('lost light minus the star, %d sectors: %.1f %.1f arcsec, error %.1f %.1f'%(len(a),*a.mean(0),*a.std(0,ddof=1)/np.sqrt(len(a))))
