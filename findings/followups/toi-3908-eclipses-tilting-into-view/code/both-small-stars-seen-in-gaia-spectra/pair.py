"""Two red dwarfs of equal light at +K and -K on the 2.936-day orbit: how much does the fit gain?"""
from three import *
import sys
def gainpair(s,K,KP,ph=0.,g=None,eq=True):
    """equal light share for both; returns signed gain and share of each"""
    g=G0 if g is None else g;sn=np.sin(2*np.pi*((t-T0)/P-ph));va,vb=g-KP*s.W-K*sn,g-KP*s.W+K*sn
    k=np.arange(len(s.sel));i,f=s.ix(va[s.sel]);m,h=s.ix(vb[s.sel]);z=((1-f)[:,None]*s.ZA[k,i]+f[:,None]*s.ZA[k,i+1]+(1-h)[:,None]*s.ZA[k,m]+h[:,None]*s.ZA[k,m+1]).sum(0)
    a=((1-f)*s.AA[k,i]+f*s.AA[k,i+1]+(1-h)*s.AA[k,m]+h*s.AA[k,m+1]).sum()+2*((1-f)*(1-h)*s.AB[k,i,m]+f*(1-h)*s.AB[k,i+1,m]+(1-f)*h*s.AB[k,i,m+1]+f*h*s.AB[k,i+1,m+1]).sum()-z@z
    y=((1-f)*s.yA[k,i]+f*s.yA[k,i+1]+(1-h)*s.yA[k,m]+h*s.yA[k,m+1]).sum();return np.sign(y)*y*y/a/SCL,y/a,a**-.5*SCL**.5
SCL=.737
def job(a):
    n,b,kc=a;s=Three(kc,tpl(n,b),tpl(n,b));r=gainpair(s,78.5,20.5);Z=np.array([[gainpair(s,K,q)[0] for q in range(-40,61,5)] for K in range(0,161,5)]);i,j=np.unravel_index(Z.argmax(),Z.shape)
    one=[];
    for sg in(1,-1):v=G0-20.5*s.W-sg*78.5*np.sin(2*np.pi*(t-T0)/P);g,x=s.fit(v);one.append((round(np.sign(x[0])*g,1),round(x[0],3)))
    return a,s.c0/SCL,r,Z.max(),(5*i,-40+5*j),one
if __name__=='__main__':
    with Pool(8) as p:
        for r in p.imap(job,[(n,b,kc) for n in('M0','M2','K3') for b in(8,15) for kc in(25.5,)]+[(n,12,kc) for n in('M2',) for kc in(24,27)],1):print(r[0],'chi2 %.0f'%r[1],'| at the predicted track: gain %.1f share each %.3f +- %.3f'%r[2],'| best of the map %.1f at K, KP'%r[3],r[4],'| star by star',r[5],flush=True)
