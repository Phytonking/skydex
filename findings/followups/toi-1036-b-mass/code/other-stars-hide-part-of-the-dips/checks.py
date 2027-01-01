"""Odd and even dips, single dip times, a dip at mid-orbit, where on the sky the light is lost, planted dips"""
import numpy as np,fit as F,lc as L,glob
S=F.segs('small'); K,B,RH,U1,U2=.0494,.28,.60,.31,.27; r=np.random.default_rng(3)
def size(S,T=F.T00+.0000,P=3.779523,n=None):
    """best size ratio with the shape fixed; error from the curve of chi2"""
    g=np.linspace(.0,.08,41); c=np.array([F.chi(S,T,P,k,B,RH,U1,U2) if k>0 else F.chi(S,T,P,1e-6,B,RH,U1,U2) for k in g]); i=c.argmin(); lo=max(i-3,0); q=np.polyfit(g[lo:i+4]**2,c[lo:i+4],2); return np.sqrt(max(-q[1]/2/q[0],0)),1/np.sqrt(q[0]),c[0]-c[i],-q[1]/2/q[0]
if __name__=='__main__':
    for n,k in (('even',0),('odd',1)):
        s=size([g for g in S if g['n']%2==k]); print('%s cycles: %d dips, size^2 %.0f +- %.0f ppm'%(n,sum(g['n']%2==k for g in S),s[3]*1e6,s[1]*1e6))
    for s in tuple(F.EXP): z=size([g for g in S if g['s']==s]); print('sector %d size^2 %.0f +- %.0f ppm'%(s,z[3]*1e6,z[1]*1e6))
    o=[]
    for g in S:
        x=np.linspace(-.03,.03,61); c=np.array([F.chi([g],F.T00+d,3.779523,K,B,RH,U1,U2) for d in x]); i=int(np.clip(c.argmin(),4,56)); q=np.polyfit(x[i-4:i+5],c[i-4:i+5],2); o.append((g['n'],g['s'],-q[1]/2/q[0]*1440,1/np.sqrt(q[0])*1440))
    o=np.array(o); print('dip times minus steady (min):',' '.join('%d:%.1f+-%.1f'%(a,c,d) for a,b,c,d in o)); X=np.c_[np.ones(len(o)),o[:,0]]; W=1/o[:,3]; z=np.linalg.lstsq(X*W[:,None],o[:,2]*W,rcond=None)[0]; print('   scatter about a steady clock: chi2 %.1f for %d'%((((o[:,2]-X@z)*W)**2).sum(),len(o)-2))
    import csv; w=csv.writer(open('p_times.csv','w'),lineterminator='\n'); w.writerow(['cycle','minutes','err']); w.writerows([[int(a),'%.2f'%c,'%.2f'%d] for a,_,c,d in o])
    # mid-orbit dip: same windows moved by half a period
    T=F.T00; F.T00=T+F.P0/2; S2=F.segs('small'); z=size(S2,T=F.T00+.0000); F.T00=T; print('mid-orbit: %d windows, size^2 %.0f +- %.0f ppm'%(len(S2),z[3]*1e6,z[1]*1e6))
    # empty windows: shifts through the orbit
    e=[]
    for f in np.r_[.14:.42:8j,.58:.86:8j]: F.T00=T+F.P0*f; s=F.segs('small'); z=size(s,T=F.T00+.0000); e.append((z[3]*1e6,z[1]*1e6))
    F.T00=T; e=np.array(e); print('16 empty places: size^2 mean %.0f, scatter %.0f, mean error %.0f ppm'%(e[:,0].mean(),e[:,0].std(),e[:,1].mean()))
    # which star dims: place of the lost light along the line from TOI-1036 to its neighbour (5.5 arcsec)
    from astropy.wcs import WCS; from astropy.io import fits
    RA2,DE2=157.8652380588,-42.2411271173; a=[]
    for f in sorted(x for x in glob.glob('d/tc_t_*/*.fits') if 'tc_t_10/' not in x and 'tc_t_99/' not in x):
        s,t,_,bg,C,rr,dt=L.load(f); w_=WCS(fits.open(f)[2].header); p1=np.array(w_.all_world2pix(L.RA,L.DE,0),float); p2=np.array(w_.all_world2pix(RA2,DE2,0),float); sep=np.hypot(*(p2-p1)); u_=(p2-p1)/sep; sc=5.52/sep
        n=np.round((t-T)/3.779523).astype(int); x=t-T-n*3.779523; M=np.median(C,0); w=rr<=1.8; yy,xx=np.mgrid[:11,:11]; ce=lambda q:np.array([(q*xx)[w].sum(),(q*yy)[w].sum()])/q[w].sum(); c0=ce(M)
        for i in np.unique(n):
            i1=(n==i)&(np.abs(x)<.055); u=(n==i)&(np.abs(x)>.08)&(np.abs(x)<.2)
            if i1.sum()<3 or min((u&(x<0)).sum(),(u&(x>0)).sum())<3: continue
            d=(C[u&(x<0)].mean(0)+C[u&(x>0)].mean(0))/2-C[i1].mean(0); z=(ce(d)-c0)*sc; a.append((s,z@u_,z@np.array([-u_[1],u_[0]])))
    a=np.array(a); m=np.median(a[:,1:],0); e=1.2533*1.4826*np.median(np.abs(a[:,1:]-m),0)/np.sqrt(len(a)); print('lost light minus all light, %d dips: toward the neighbour %.2f +- %.2f arcsec, sideways %.2f +- %.2f; expected about -0.7 if TOI-1036 dims, +4.8 if the neighbour dims'%(len(a),m[0],e[0],m[1],e[1]))
