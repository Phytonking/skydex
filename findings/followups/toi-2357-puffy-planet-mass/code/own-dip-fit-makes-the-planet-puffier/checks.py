"""Odd and even dips, single dip times, a dip at mid-orbit, where on the sky the light is lost, planted dips"""
import numpy as np,fit as F,lc as L,glob
S=F.segs('small'); K,B,RH,U1,U2=.0745,.74,.64,.25,.29; r=np.random.default_rng(3)
def size(S,T=F.T00+.0009,P=7.0924995,n=None):
    """best size ratio with the shape fixed; error from the curve of chi2"""
    g=np.linspace(.0,.11,56); c=np.array([F.chi(S,T,P,k,B,RH,U1,U2) if k>0 else F.chi(S,T,P,1e-6,B,RH,U1,U2) for k in g]); i=c.argmin(); lo=max(i-3,0); q=np.polyfit(g[lo:i+4]**2,c[lo:i+4],2); return np.sqrt(max(-q[1]/2/q[0],0)),1/np.sqrt(q[0]),c[0]-c[i],-q[1]/2/q[0]
if __name__=='__main__':
    for n,k in (('even',0),('odd',1)):
        s=size([g for g in S if g['n']%2==k]); print('%s cycles: %d dips, size^2 %.0f +- %.0f ppm'%(n,sum(g['n']%2==k for g in S),s[3]*1e6,s[1]*1e6))
    for s in (10,37,64,101,102): z=size([g for g in S if g['s']==s]); print('sector %d size^2 %.0f +- %.0f ppm'%(s,z[3]*1e6,z[1]*1e6))
    o=[]
    for g in S:
        x=np.linspace(-.03,.03,61); c=np.array([F.chi([g],F.T00+.0009+d,7.0924995,K,B,RH,U1,U2) for d in x]); i=int(np.clip(c.argmin(),4,56)); q=np.polyfit(x[i-4:i+5],c[i-4:i+5],2); o.append((g['n'],g['s'],-q[1]/2/q[0]*1440,1/np.sqrt(q[0])*1440))
    o=np.array(o); print('dip times minus steady (min):',' '.join('%d:%.1f+-%.1f'%(a,c,d) for a,b,c,d in o)); X=np.c_[np.ones(len(o)),o[:,0]]; W=1/o[:,3]; z=np.linalg.lstsq(X*W[:,None],o[:,2]*W,rcond=None)[0]; print('   scatter about a steady clock: chi2 %.1f for %d'%((((o[:,2]-X@z)*W)**2).sum(),len(o)-2))
    import csv; w=csv.writer(open('p_times.csv','w'),lineterminator='\n'); w.writerow(['cycle','minutes','err']); w.writerows([[int(a),'%.2f'%c,'%.2f'%d] for a,_,c,d in o])
    # mid-orbit dip: same windows moved by half a period
    T=F.T00; F.T00=T+F.P0/2; S2=F.segs('small'); z=size(S2,T=F.T00+.0009); F.T00=T; print('mid-orbit: %d windows, size^2 %.0f +- %.0f ppm'%(len(S2),z[3]*1e6,z[1]*1e6))
    # empty windows: shifts through the orbit
    e=[]
    for f in np.r_[.1:.45:8j,.55:.9:8j]: F.T00=T+F.P0*f; s=F.segs('small'); z=size(s,T=F.T00+.0009); e.append((z[3]*1e6,z[1]*1e6))
    F.T00=T; e=np.array(e); print('16 empty places: size^2 mean %.0f, scatter %.0f, mean error %.0f ppm'%(e[:,0].mean(),e[:,0].std(),e[:,1].mean()))
    # planted
    D=dict(np.load('d/lc.npz')); out=[]
    for f in np.r_[.1:.45:6j,.55:.9:6j]:
        D2={k:v.copy() for k,v in D.items()}; T2=T+.0009+F.P0*f
        for s in F.EXP: t=D2[f'{s}_t']; x=(t-T2+F.P0/2)%7.0924995-F.P0/2; D2[f'{s}_small']*=1-F.dip(x,K,B,RH,U1,U2,max(301,F.EXP[s]))
        F.T00=T+F.P0*f; z=size(F.segs('small',D=D2),T=T2); out.append((z[0],z[1]/2/z[0]))
    F.T00=T; out=np.array(out); print('planted size %.4f: got back mean %.4f, scatter %.4f, error %.4f (12 places)'%(K,out[:,0].mean(),out[:,0].std(),out[:,1].mean()))
    # sky place of the lost light
    a=[]
    for f in sorted(glob.glob('d/tc_t_*/*.fits')):
        s,t,_,bg,C,rr,dt=L.load(f); n=np.round((t-T)/F.P0).astype(int); x=t-T-.0009-n*7.0924995; d=np.zeros((11,11)); v=np.zeros((11,11)); m=0
        for i in np.unique(n):
            i1=(n==i)&(np.abs(x)<.045); u=(n==i)&(np.abs(x)>.08)&(np.abs(x)<.2)
            if i1.sum()<3 or min((u&(x<0)).sum(),(u&(x>0)).sum())<3: continue
            d+=(C[u&(x<0)].mean(0)+C[u&(x>0)].mean(0))/2-C[i1].mean(0); m+=1
        M=np.median(C,0); w=rr<=2.; yy,xx=np.mgrid[:11,:11]; ce=lambda q:np.array([(q*xx)[w].sum(),(q*yy)[w].sum()])/q[w].sum(); z=ce(d)-ce(M); a.append(z*21); print('sector',s,'dips',m,'place of the lost light minus the star (arcsec): %.1f %.1f'%tuple(z*21))
    a=np.array(a); print('mean offset %.1f %.1f arcsec, error of the mean %.1f %.1f'%(*a.mean(0),*a.std(0,ddof=1)/np.sqrt(len(a))))
