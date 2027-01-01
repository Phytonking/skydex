"""One wide orbit from three kinds of data: spectra, eclipse times (my own, ecl.npy) and Gaia positions; each predicted from the others."""
import csv,sys,numpy as np
from two import *
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9);KM=4.740470
b=np.load('best.npy');T_=open('best.txt').read().split();Ts=[tpl(T_[0],int(T_[1])),tpl(T_[2],int(T_[3]))]
d=reduce_epochs(list(csv.DictReader(open('d/T_EPOCH_ASTROMETRY'))));tb=936.875+365.25*d['t'];NA=len(tb)
Z=np.load('ecl.npy');ec,eo,ee=Z[:,1],Z[:,2],Z[:,3];et=T1+ec*P1;JE,JA=1.5,.03
def orb(q):g,KA,KP,KC,h,k,T,P2=q[:8];e=min(np.hypot(h,k),.9);return KP,KC,e,np.arctan2(k,h),T*P2,P2
def delay(q,x):
    """lateness of the eclipses in minutes: + = pair further away"""
    KP,KC,e,w,T,P2=orb(q);E=kepler(2*np.pi*((x-T)/P2%1),e);return KP*P2*1440*np.sqrt(1-e*e)/(2*np.pi)/299792.458*((np.cos(E)-e)*np.sin(w)+np.sqrt(1-e*e)*np.sin(E)*np.cos(w))
def rs(q,sel=None):return res(vel(q[:7],q[7]),Ts,sel)[0]/.87
def re(q,i=None,off=False):
    i=np.arange(len(ec)) if i is None else i;W=1/np.hypot(ee[i],JE);A=np.c_[np.ones(len(i)),ec[i]/100]*W[:,None];y=(eo[i]-delay(q,et[i]))*W;c=np.linalg.lstsq(A,y,rcond=None)[0];return (y-A@c,c) if off else y-A@c
def ra(q,i=None):
    """positions: q[8:11] = node, cos tilt, size of the light orbit (mas; + : light moves with the pair)"""
    KP,KC,e,w,T,P2=orb(q);O,ci,a=q[8:11];E=kepler(2*np.pi*((tb-T)/P2%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);c,s,C_,Zz=np.cos(w),np.sin(w),np.cos(O),np.sin(O);S,Q=np.sin(d['psi']),np.cos(d['psi'])
    o=a*(S*((c*Zz+s*C_*ci)*X+(-s*Zz+c*C_*ci)*Y)+Q*((c*C_-s*Zz*ci)*X+(-s*C_-c*Zz*ci)*Y));W=1/np.hypot(d['s'],JA);A=np.array([S,Q,S*d['t'],Q*d['t'],d['f']]).T*W[:,None];y=(d['y']-o)*W;i=np.arange(NA) if i is None else i;A,y=A[i],y[i];p=np.linalg.lstsq(A,y,rcond=None)[0];ra.plx=p[4];return y-A@p
XS=[2,2,3,3,.1,.1,.05,2,.2,.1,.02]
def fit(use,q0,hold=(),sel=(None,None,None)):
    fr=[i for i in range(11) if i not in hold and (i<8 or 'a' in use) and ('s' in use or i not in(0,1,3)) and ('s' in use or 'e' in use or i!=2)]
    def full(z):q=np.array(q0,float);q[fr]=z;return q
    def f(z):q=full(z);return np.concatenate(([rs(q,sel[0])] if 's' in use else [])+([re(q,sel[1])] if 'e' in use else [])+([ra(q,sel[2])] if 'a' in use else []))
    lo=np.array([-99,-90,-90,-90,-.9,-.9,-9,300,-20,-.9999,-3])[fr];hi=np.array([99,90,90,90,.9,.9,9,500,20,.9999,3])[fr];r=least_squares(f,np.array(q0,float)[fr],x_scale=np.array(XS)[fr],bounds=(lo,hi),diff_step=1e-3,max_nfev=40);return 2*r.cost,full(r.x)
def best(use,S,**k):return min((fit(use,s,**k) for s in S),key=lambda r:r[0])
def show(n,c,q,use):print('%-24s chi2 %.1f'%(n,c),'P2 %.1f e %.3f w %.0f T %.3f KA %.2f Kpair %.2f KC %.2f'%(q[7],np.hypot(q[4],q[5]),np.degrees(np.arctan2(q[5],q[4]))%360,q[6],*q[1:4]),'| timing half-size %.2f min'%(np.ptp(delay(q,np.linspace(0,q[7],200)))/2),'| tilt %.1f node %.0f light %.4f mas plx %.3f'%(np.degrees(np.arccos(q[9])),np.degrees(q[8])%360,q[10],ra.plx) if 'a' in use else '')
def info(q):
    f=1.036149e-7*q[7]*(q[2]+q[3])**3*(1-np.hypot(q[4],q[5])**2)**1.5;si=np.sqrt(1-q[9]**2);M=f/si**3;mp=M*q[3]/(q[2]+q[3]);mc=M-mp;fm=1.036149e-7*P1*abs(q[1])**3
    def m2(mp):
        x=.2
        for _ in range(60):x=(fm*mp**2)**(1/3)
        return x
    b_=m2(mp);a=((M)*(q[7]/365.25)**2)**(1/3);return mp-b_,b_,mc,a
if __name__=='__main__':
    q=np.r_[b,402.47,2.6,-.1,-.12];S=[np.r_[b,402.47,O,ci,a] for O in(0,1.5,3,4.5) for ci in(-.1,.1) for a in(.12,)]
    c,x=best('a',[np.r_[0,0,0,0,.1*np.cos(u),.1*np.sin(u),T,402.5,O,ci,.12] for O in(0,1.5,3,4.5) for ci in(-.1,.1) for T in(0,.3,.6) for u in(0,2,4)])
    for j in np.geomspace(.003,.3,120):
        JA=j
        if (ra(x)**2).sum()<NA-12:break
    print('positions',NA,'extra noise %.3f'%JA)
    c,x=best('a',[x]);show('positions alone',c,x,'a');xs=x
    c,s=fit('s',q);show('spectra alone',c,s,'s')
    y,o=re(s,off=True);print('   eclipse times against the spectra orbit: chi2 %.1f for %d, no orbit %.1f'%((y**2).sum(),len(y)-2,(re(np.r_[s[:2],0,s[3:]])**2).sum()),'fixed shape, free size: ',end='')
    g=[((re(np.r_[s[:2],k,s[3:]])**2).sum(),k) for k in np.arange(-40,61,1.)];m=min(g);print('best swing %.0f km/s (range %.0f to %.0f)'%(m[1],min(k for v,k in g if v<m[0]+1),max(k for v,k in g if v<m[0]+1)))
    c,j=best('sa',[np.r_[s[:8],z] for z in((O,ci,a) for O in(0,1.5,3,4.5) for ci in(-.1,.1) for a in(.12,))]);show('spectra + positions',c,j,'a')
    c,j3=fit('sae',j);show('all three',c,j3,'a');A,B,CC,a=info(j3);print('masses A %.2f, eclipsing body %.3f, C %.2f; gap %.3f au'%(A,B,CC,a));bC=b_=res(vel(j3[:7],j3[7]),Ts)[1];l=bC[1]/bC.sum();mf=CC/(A+B+CC);print('light orbit expected %.4f mas for %.3f of the light from C; seen %.4f'%((mf-l)*a*(ra.plx+.053),l,j3[10]))
    re_,o=re(j3,off=True);print('joint: eclipse chi2 %.1f'%(re_**2).sum());np.savez('j3.npz',q=j3,JA=JA)
