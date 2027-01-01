"""HARPS alone: swing at the published orbit, then ANY one-year orbit (period, stretch, timing, angle free) scaled to the published swing: does one fit both telescopes?"""
import csv,sys,numpy as np
from multiprocessing import Pool
from base import *
def harps(col='v',ecol='e'):
    R=[r for r in csv.DictReader(open('own_h.csv')) if float(r['e'])<3]; t,v,e=(np.array([float(r[k]) for r in R]) for k in('bjd',col,ecol)); return nightly(t,v,e,.1)
def shape(t,P,tp,ec,w):
    M=2*np.pi*((t-tp)/P%1); E=M+ec*np.sin(M)
    for _ in range(40): E-=(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2)); return np.cos(n+w)+ec*np.cos(w)
tA,vA,eA=aat(); tH,vH,eH=harps(); JA0=jit(np.c_[np.ones(len(tA))],vA,eA); JH0=jit(np.c_[np.ones(len(tH))],vH,eH)
PP=np.arange(336,390,1.5); TP=np.arange(24)/24; EC=np.arange(0,.91,.1); W=np.arange(0,2*np.pi,np.pi/12)
def lin(f,t,v,s):
    A=np.c_[f,np.ones(len(t))]; m,B=wls(A,v,s); return m[0],B[0,0]**.5,(((v-A@m)/s)**2).sum()
def grid(a):
    P,sA,sH,vH_,vA_=a; o=[]; cA=(((vA_-np.average(vA_,weights=sA**-2))/sA)**2).sum(); cH=(((vH_-np.average(vH_,weights=sH**-2))/sH)**2).sum()
    for ec in EC:
        for tp in TP:
            for w in(W if ec else [0]):
                fA,fH=shape(tA,P,2450802.6+tp*P,ec,w),shape(tH,P,2450802.6+tp*P,ec,w); K,s,x=lin(fA,tA,vA_,sA); Kh,sh,xh=lin(fH,tH,vH_,sH)
                # one swing for both telescopes
                a1,b1=1/s**2,1/sh**2; Kj=(K*a1+Kh*b1)/(a1+b1); xj=x+(Kj-K)**2*a1+xh+(Kj-Kh)**2*b1; o.append((P,ec,tp,w,K,s,cA-x,Kh,sh,cH-xh,Kj,cA+cH-xj))
    return o
def run(p,sA,sH,vH_=None,vA_=None): return np.array(sum(p.map(grid,[(P,sA,sH,vH if vH_ is None else vH_,vA if vA_ is None else vA_) for P in PP],chunksize=1),[]))
if __name__=='__main__':
    print('AAT %d nights, scatter %.1f; HARPS %d nights, own speeds, scatter %.1f m/s'%(len(tA),vA.std(),len(tH),vH.std()))
    with Pool(9) as p:
        G=run(p,np.hypot(eA,JA0),np.hypot(eH,JH0)); b=G[G[:,6].argmax()]; f=shape(tA,*b[:1],2450802.6+b[2]*b[0],b[1],b[3]); JA=jit(np.c_[f,np.ones(len(tA))],vA,eA)
        G=run(p,np.hypot(eA,JA),np.hypot(eH,JH0)); G=G[G[:,4]>0]; b=G[G[:,6].argmax()]; c=G[(G[:,1]==0)]; c=c[c[:,6].argmax()]; g=G[abs(G[:,1]-.4)<.01]; g=g[g[:,6].argmax()]
        print('extra error AAT %.1f (with an orbit) or %.1f (without), HARPS %.1f'%(JA,JA0,JH0)); O=[('round',c),('e 0.4',g),('best of all',b)]
        for n,q in O:
            print(f'AAT alone, {n}: P {q[0]:.0f} d, e {q[1]:.1f}, swing {q[4]:.1f}+-{q[5]:.1f}, chi2 gain {q[6]:.0f} -> HARPS at that orbit {q[7]:.2f}+-{q[8]:.2f} m/s')
            for cn,cc in (('blue',('blue','eb')),('middle',('mid','em')),('red',('red','er'))):
                t,v,e=harps(*cc); z=lin(shape(t,q[0],2450802.6+q[2]*q[0],q[1],q[3]),t,v,np.hypot(e,jit(np.c_[np.ones(len(t))],v,e))); print('    %s light %.2f+-%.2f'%(cn,z[0],z[1]))
        a=2*np.pi*(tH-2451545)/363.2; A=np.c_[np.sin(a),np.cos(a),np.ones(len(tH))]; m,B=wls(A,vH,np.hypot(eH,JH0)); print('HARPS alone, round orbit with any timing: %.2f+-%.2f m/s'%(np.hypot(*m[:2]),np.sqrt(np.trace(B[:2,:2])/2)))
        print('any orbit in both telescopes: best AAT-only gain %.0f; best joint gain %.0f'%(G[:,6].max(),G[:,11].max()))
        q=G[G[:,11].argmax()]; print('   best joint orbit: P %.0f, e %.1f, swing %.1f (AAT %.1f+-%.1f, HARPS %.1f+-%.1f)'%(q[0],q[1],q[10],q[4],q[5],q[7],q[8]))
        k=(G[:,6]>G[:,6].max()-9); print('   %d orbits fit AAT within chi2 9 of its best; HARPS swing at them %.1f to %.1f m/s, largest HARPS/AAT ratio %.2f; lowest disagreement %.1f sigma'%(k.sum(),G[k,7].min(),G[k,7].max(),(G[k,7]/G[k,4]).max(),(abs(G[k,4]-G[k,7])/np.hypot(G[k,5],G[k,8])).min()))
        # how far do stretched orbits agree: the cost in AAT of the orbits that HARPS allows
        d=(G[:,4]-G[:,7])/np.hypot(G[:,5],G[:,8]); ok=(abs(d)<2)&(G[:,4]>0); z=G[ok]; w=z[z[:,6].argmax()]; print('   best orbit that both accept within 2 sigma: P %.0f e %.1f, AAT %.1f+-%.1f, HARPS %.1f+-%.1f, AAT chi2 gain %.0f of %.0f'%(w[0],w[1],w[4],w[5],w[7],w[8],w[6],G[:,6].max()))
        # planted: published-like planets in shuffled HARPS residuals, and no planet at all
        r=np.random.default_rng(1)
        for n,q in O[:2]:
            f=shape(tH,q[0],2450802.6+q[2]*q[0],q[1],q[3]); K=[lin(f,tH,r.permutation(vH-vH.mean())+q[4]*f,np.hypot(eH,JH0))[0] for _ in range(4000)]; N=[lin(f,tH,r.permutation(vH-vH.mean()),np.hypot(eH,JH0))[0] for _ in range(4000)]; print('planted %s, %.1f m/s: got %.1f, scatter %.1f, lowest of 4000 %.1f | no planet: scatter %.1f, highest %.1f'%(n,q[4],np.mean(K),np.std(K),min(K),np.std(N),max(N)))
        m,B=wls(np.c_[berv(tH,RA,DE),np.ones(len(tH))],vH,np.hypot(eH,JH0)); print('HARPS speeds against Earth speed: %.2f+-%.2f'%(m[0],B[0,0]**.5))
    x=np.arange(0,366,5.); a=2*np.pi*(tA-2451544.5)/365.25; m,_=wls(np.c_[np.sin(a),np.cos(a),np.ones(len(tA))],vA,np.hypot(eA,JA)); o=csv.writer(open('p_wave.csv','w'),lineterminator='\n'); o.writerow(['day_of_year','speed_m_s']); [o.writerow(['%.0f'%d,'%.2f'%(m[0]*np.sin(2*np.pi*d/365.25)+m[1]*np.cos(2*np.pi*d/365.25)+m[2]-np.median(vA))]) for d in x]
    o=csv.writer(open('p_harps.csv','w'),lineterminator='\n'); o.writerow(['day_of_year','speed_m_s']); dy=lambda t:(t-2451544.5)%365.25
    [o.writerow(['%.1f'%dy(a),'%.2f'%b]) for a,b in sorted(zip(tH,vH-np.median(vH)),key=lambda x:dy(x[0]))]
    o=csv.writer(open('p_aat.csv','w'),lineterminator='\n'); o.writerow(['day_of_year','speed_m_s']); [o.writerow(['%.1f'%dy(a),'%.2f'%b]) for a,b in sorted(zip(tA,vA-np.median(vA)),key=lambda x:dy(x[0]))]
    u={r['bjd'][:12]:r for r in csv.DictReader(open('entry/harps_nights.csv'))}; x=np.array([float(r['bjd']) for r in u.values()]); y=np.array([float(r['serval_m_s']) for r in u.values()]); i=[abs(x-a).argmin() for a in tH]; k=abs(x[i]-tH)<.5; D=vH[k]-y[i][k]; print('against the entry\'s SERVAL speeds: %d nights, scatter of the difference %.2f m/s, r %.2f'%(k.sum(),D.std(),np.corrcoef(vH[k],y[i][k])[0,1]))
