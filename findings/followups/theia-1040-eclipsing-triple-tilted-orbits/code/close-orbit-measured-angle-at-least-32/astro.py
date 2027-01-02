"""Wide orbit from the 59 Gaia positions of the entry: our own fit. For a fixed tilt: size, direction, time of closest approach."""
import csv,numpy as np
from scipy.optimize import least_squares
T,PSI,PLX,Y,SIG=np.array([[float(x) for x in r] for r in list(csv.reader(open('entry/gaia_transits.csv')))[1:]]).T
T=T+2739.375   # days since JD 2455197.5
S,C=np.sin(PSI),np.cos(PSI);TY=(T-T.mean())/365.25;BASE=np.c_[S,C,TY*S,TY*C,PLX]
def kep(t,P,e,Tp):
    M=2*np.pi*(((t-Tp)/P+.5)%1-.5);E=M+e*np.sin(M)
    for _ in range(25):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
def orb(p,inc):
    """along-scan orbit; p = P e Tp a[mas] w O"""
    P,e,Tp,a,w,O=p;X,Z=kep(T,P,e,Tp);ci=np.cos(inc);cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    A,B,F,G=a*(cw*cO-sw*sO*ci),a*(cw*sO+sw*cO*ci),a*(-sw*cO-cw*sO*ci),a*(-sw*sO+cw*cO*ci);return (A*X+F*Z)*C+(B*X+G*Z)*S
SC=1.;KEEP=np.ones(len(T),bool)
def res(p,inc,full=False):
    W=KEEP/(SIG*SC);r=(Y-orb(p,inc))*W;A=BASE*W[:,None];z=np.linalg.lstsq(A,r,rcond=None)[0];return z if full else r-A@z
def best(inc,x0=None):
    o=None
    for w in(0,1.57,3.14,4.71) if x0 is None else(0,):
        for O in(0,1.,2.) if x0 is None else(0,):
            r=least_squares(res,[342,.23,2676.,.37,w,O] if x0 is None else x0,args=(inc,),x_scale=[3,.05,20,.05,.3,.3],bounds=([300,0,2400,.01,-20,-20],[400,.9,2950,5,20,20]))
            if o is None or r.cost<o.cost:o=r
    return 2*o.cost,o.x
if __name__=='__main__':
    c=[]
    for i in(90,100,110,120,130,135,140,145,150,155,160,165,170,175):
        q,x=best(np.radians(i));z=res(x,np.radians(i),True);c.append(q);print('tilt %d chi2 %.1f'%(i,q),'P %.0f e %.2f Tp %.0f a %.3f mas w %.0f O %.0f'%(*x[:4],*(np.degrees(x[4:])%360)),'parallax %.3f'%z[4],'| a = %.2f au'%(x[3]/z[4]),'sin part: delay semi-size %.2f min'%(x[3]/z[4]*np.sin(np.radians(i))*499.005/60),flush=True)
