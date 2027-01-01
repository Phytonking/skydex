"""Three stars pulling on each other: own integrator, started from the published elements. Lengths AU, days; line of sight z (towards us)."""
import json,csv,numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
G=2.959122082855911e-4; CL=173.1446; T0=1612.0
Q=json.load(open('entry/three_star_fit.json'))['parameters']
def kep(P,lam,ec,es,inc,O,M):
    e=np.hypot(ec,es); w=np.arctan2(es,ec); m=lam-w; E=m
    for _ in range(50): E=E-(E-e*np.sin(E)-m)/(1-e*np.cos(E))
    n=2*np.pi/P; a=(G*M/n**2)**(1/3); x=a*(np.cos(E)-e); y=a*np.sqrt(1-e*e)*np.sin(E); d=n*a/(1-e*np.cos(E)); vx=-d*np.sin(E); vy=d*np.sqrt(1-e*e)*np.cos(E)
    c,s=np.cos(w),np.sin(w); o=[]
    for p,q in ((x,y),(vx,vy)): u,v=p*c-q*s,p*s+q*c; o.append(np.array([u*np.cos(O)-v*np.cos(inc)*np.sin(O),u*np.sin(O)+v*np.cos(inc)*np.cos(O),v*np.sin(inc)]))
    return o
def start(q):
    M12=q['M12']; mA=M12/(1+q['q1']); mB=M12-mA; mC=q['q3']*M12; r,v=kep(q['P1'],q['lam1'],q['ec1'],q['es1'],q['i1'],0.,M12); R,V=kep(q['P2'],q['lam2'],q['ec2'],q['es2'],q['i2'],q['O2'],M12+mC); M=M12+mC
    f=lambda r,R:np.array([-mC/M*R-mB/M12*r,-mC/M*R+mA/M12*r,M12/M*R]); return np.array([mA,mB,mC]),f(r,R),f(v,V)
def run(q,lo=1600.,hi=4180.,step=.05):
    m,x,v=start(q)
    def F(t,y):
        x=y[:9].reshape(3,3); a=np.zeros((3,3))
        for i,j in ((0,1),(0,2),(1,2)): d=x[j]-x[i]; k=G*d/(d@d)**1.5; a[i]+=m[j]*k; a[j]-=m[i]*k
        return np.r_[y[9:],a.ravel()]
    y0=np.r_[x.ravel(),v.ravel()]; g1=np.arange(T0,hi+step,step); g0=np.arange(T0,lo-step,-step); A=solve_ivp(F,(T0,g1[-1]),y0,'DOP853',t_eval=g1,rtol=1e-10,atol=1e-12).y.T; B=solve_ivp(F,(T0,g0[-1]),y0,'DOP853',t_eval=g0,rtol=1e-10,atol=1e-12).y.T
    return m,CubicSpline(np.r_[g0[::-1],g1[1:]],np.r_[B[::-1],A[1:]])
def eclipses(S,lo,hi,rmax):
    """closest approaches on the sky, light travel time included: time, pair (front, back), distance in AU"""
    t=np.arange(lo,hi,.01); Y=S(t); o=[]
    for i,j in ((0,1),(0,2),(1,2)):
        d=Y[:,3*j:3*j+2]-Y[:,3*i:3*i+2]; r=np.hypot(*d.T); k=np.flatnonzero((r[1:-1]<r[:-2])&(r[1:-1]<=r[2:])&(r[1:-1]<rmax))+1
        for a in k: u=np.polyfit(t[a-2:a+3]-t[a],r[a-2:a+3]**2,2); tt=t[a]-u[1]/2/u[0]; z=S(tt); fr,bk=(i,j) if z[3*i+2]>z[3*j+2] else (j,i); o.append((tt-.5*(z[3*i+2]+z[3*j+2])/CL,'ABC'[fr]+'ABC'[bk],np.sqrt(max(u[2]-u[1]**2/4/u[0],0))))
    return sorted(o)
if __name__=='__main__':
    m,S=run(Q); E=eclipses(S,1601,4170,.012); print('masses in the published unit',m)
    for r in csv.DictReader(open('entry/eclipse_times.csv')): t=float(r['time_btjd']); b=min(E,key=lambda e:abs(e[0]-t)); print(r['tess_sector'],r['kind'],t,b[1],'%.5f'%b[0],'%.1f min'%((b[0]-t)*1440),'distance %.4f Rsun %.2f'%(b[2],b[2]*215.03))
