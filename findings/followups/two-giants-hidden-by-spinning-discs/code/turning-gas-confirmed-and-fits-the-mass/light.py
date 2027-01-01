"""Eclipses: blind period search in the Gaia light alone, then the shape (Gaia and the entry's ASAS-SN / ASAS-3 table)"""
import csv,numpy as np,load as L,orb as O
from scipy.optimize import least_squares
def trap(t,P,tc,w,ing): x=np.abs((t-tc+P/2)%P-P/2); return np.clip((w/2-x)/ing,0,1)
def blind(s):
    t,f=L.phot(s); m=-2.5*np.log10(f); m=m-np.median(m); b=[]
    for P in 1/np.arange(1/900,1/40,.02/(t[-1]-t[0])):
        for d in (.12,.17,.24):
            n=int(3/d); x=(t%P)/P
            for j in range(n):
                i=((x-j/n)%1)<d; k=i.sum()
                if k<4 or k>len(t)-4: continue
                # two levels: squares saved, in units of the scatter left
                a,c=m[i],m[~i]; 
                if a.mean()<c.mean(): continue
                r=((a-a.mean())**2).sum()+((c-c.mean())**2).sum(); b.append((1-r/((m-m.mean())**2).sum(),P,d,(x[i].mean(),j/n)[1]))
    b.sort(reverse=True); return len(t),b
if __name__=='__main__':
    R=list(csv.DictReader(open('entry/light_curves.csv')))
    for s,q in (('A','1'),('B','2')):
        n,b=blind(s); P=b[0][1]; o=next(v for v in b if abs(v[1]/P-1)>.04); print('%s blind, %d Gaia visits: best period %.1f d explains %.2f of the scatter; next different %.1f d %.2f'%(s,n,P,b[0][0],o[1],o[0]))
        t,f=L.phot(s); m=-2.5*np.log10(f); bp=[L.phot(s,k) for k in('bp','rp')]
        for k,(a,c) in zip(('BP','RP'),bp): x=np.abs((a-O.MID[s]+O.PER[s]/2)%O.PER[s]-O.PER[s]/2); y=-2.5*np.log10(c); print('   %s fainter in the middle (+-12 d) by %.2f mag (%d visits)'%(k,np.median(y[x<12])-np.median(y[x>60]),(x<12).sum()))
        S={'Gaia G':(t,m-np.median(m))}
        for r in R:
            if r['star']==q and r['instrument']!='Gaia G': S.setdefault(r['instrument'],([],[])); S[r['instrument']][0].append(float(r['jd'])-2457000); S[r['instrument']][1].append(float(r['mag_fainter']))
        S={k:(np.array(a),np.array(b_)) for k,(a,b_) in S.items()}; N=list(S); p0=[O.PER[s],O.MID[s],90 if s=='A' else 70,25]+[.5 if s=='A' else .3]*len(N)+[0]*len(N); sc={k:.05 for k in N}
        for it in range(4):
            f_=lambda p:np.concatenate([(v[1]-p[4+len(N)+i]-p[4+i]*trap(v[0],p[0],p[1],p[2],max(p[3],1)))/sc[k] for i,(k,v) in enumerate(S.items())])
            z=least_squares(f_,p0,loss='soft_l1',x_scale=[.1,1,3,3]+[.05]*2*len(N)); p0=z.x; i0=0
            for i,(k,v) in enumerate(S.items()): r=v[1]-p0[4+len(N)+i]-p0[4+i]*trap(v[0],p0[0],p0[1],p0[2],max(p0[3],1)); sc[k]=1.4826*np.median(np.abs(r))
        e=np.sqrt(np.diag(np.linalg.pinv(z.jac.T@z.jac))); print('   period %.2f +- %.2f, middle %.1f +- %.1f, first to last contact %.0f +- %.0f d, way in %.0f +- %.0f d'%(p0[0],e[0],p0[1],e[1],p0[2],e[2],p0[3],e[3]),{k:(round(p0[4+i],2),'+-%.2f'%e[4+i],len(S[k][0]),'scatter %.3f'%sc[k]) for i,k in enumerate(N)})
        nx=p0[1]+np.ceil((4650-p0[1])/p0[0])*p0[0]; import datetime as dt; print('   next middle',(dt.datetime(2014,12,8,12)+dt.timedelta(days=float(nx))).strftime('%d %b %Y'),'+- %.1f d'%np.hypot(e[1],(nx-p0[1])/p0[0]*e[0])); np.save(f'd/lc_{s}.npy',np.r_[p0[:4],e[:4]])
