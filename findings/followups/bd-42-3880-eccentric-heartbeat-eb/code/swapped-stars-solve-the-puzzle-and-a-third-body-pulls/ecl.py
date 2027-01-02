"""Every eclipse of BD+42 3880 in TESS: time, depth, width. Common shape per kind, own level, slope, bend for each eclipse."""
import numpy as np,pickle,sys
from lc import P,T0,SS
CL=pickle.load(open("clean.pkl","rb"))
def raw(s,rad):return CL[s][0],CL[s][1],None
SS=SS[1:]
from scipy.optimize import least_squares
PH={0:0.,1:.75797};W=.42
def shape(x,s,g):return 1-(1-np.exp(1-np.cosh(np.clip(x/s,-20,20))))**g
def cut():
    o=[]
    for s in SS:
        try:t,f,b=raw(s,2.5)
        except Exception as e:print('sector',s,'failed',e);continue
        f=f/np.median(f)
        for k,ph in PH.items():
            for E in range(int((t[0]-T0)/P)-2,int((t[-1]-T0)/P)+2):
                c=T0+(E+ph)*P;m=abs(t-c)<W;st=np.median(np.diff(t))
                if m.sum()<.85*2*W/st or not((t[m]<c-.15).sum()>.1/st and (t[m]>c+.15).sum()>.1/st):continue
                x=t[m]-c;y=f[m];o.append([s,k,E,c,x,y/np.median(y[abs(x)>.2]),st])
    return o
def solve(C,k):
    G=[q for q in C if q[1]==k];n=len(G)
    def lin(q,dt,s,g):X=np.c_[np.ones(len(q[4])),q[4],q[4]**2,-avg(q,dt,s,g)];z=np.linalg.lstsq(X,q[5],rcond=None)[0];return z,q[5]-X@z
    def avg(q,dt,s,g):h=q[6];return sum(shape(q[4]-dt+h*u,s,g) for u in(-.375,-.125,.125,.375))/4
    def f(p):return np.concatenate([lin(q,p[2+i]/1440,np.exp(p[0]),np.exp(p[1]))[1]/q[7] for i,q in enumerate(G)])
    for q in G:q.append(1e-3) if len(q)<8 else None
    p=np.r_[np.log(.08),0.,np.zeros(n)]
    for _ in range(3):
        r=least_squares(f,p,x_scale=np.r_[.1,.2,np.full(n,1.)],loss='soft_l1');p=r.x
        for i,q in enumerate(G):q[7]=max(1.48*np.median(abs(lin(q,p[2+i]/1440,np.exp(p[0]),np.exp(p[1]))[1])),1e-5)
    C_=np.linalg.inv(r.jac.T@r.jac).diagonal()**.5;s,g=np.exp(p[:2]);x=np.linspace(0,.4,4001);hw=x[np.argmin(abs(shape(x,s,g)-.5*shape(0,s,g)))];print('kind',k,'n',n,'FWHM %.2f h'%(48*hw))
    return [(q[0],k,q[2],q[3],p[2+i],C_[2+i],lin(q,p[2+i]/1440,s,g)[0][3],q[7]) for i,q in enumerate(G)]
if __name__=='__main__':
    C=cut();R=solve(C,0)+solve(C,1);pickle.dump(R,open('ecl.pkl','wb'))
    for r in sorted(R,key=lambda r:r[3]):print('sector %d %s day %.2f late %+.2f +- %.2f min, depth %.2f%%, noise %.5f'%(r[0],('main','second')[r[1]],r[3],r[4],r[5],100*r[6],r[7]))
