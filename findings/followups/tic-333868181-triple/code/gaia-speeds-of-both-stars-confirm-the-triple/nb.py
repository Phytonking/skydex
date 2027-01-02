"""Three-body model of NEV402 (own code, not the finding's). Times BTJD, masses in Suns, speeds km/s, + = away from us."""
import ctypes,os,numpy as np
from speeds import mean
L=ctypes.CDLL(os.path.abspath('libthree.so'));pd_=np.ctypeslib.ndpointer(float,flags='C')
L.run.argtypes=[pd_,pd_,ctypes.c_double,ctypes.c_double,ctypes.c_double,ctypes.c_int,pd_,pd_,ctypes.c_int,pd_,pd_,pd_]
GG=2.959122082855911e-4;TE=1746.9291;PB=15.615375;PH=.639956;TMID=2700.;AUD=1731.456837;LT=499.004784/86400;RS=.00465047
def kep(M,P,e,inc,Om,w,f):
    a=(GG*M*(P/2/np.pi)**2)**(1/3);r=a*(1-e*e)/(1+e*np.cos(f));h=np.sqrt(GG*M*a*(1-e*e));u=w+f;vr=GG*M/h*e*np.sin(f);vt=h/r
    X=np.array([np.cos(Om),np.sin(Om),0]);Y=np.array([-np.sin(Om)*np.cos(inc),np.cos(Om)*np.cos(inc),np.sin(inc)]);R=np.cos(u)*X+np.sin(u)*Y;T=-np.sin(u)*X+np.cos(u)*Y;return r*R,vr*R+vt*T
def true(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(15):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
def start(m,Pi,kc,ks,ii,dn,Po,ec,es,lam,io,Om,T=TE):
    """kc,ks: e cos w, e sin w of B around A; pair starts at the primary eclipse (B in front). lam: mean longitude of the outer orbit at TMID, degrees."""
    a,b,c=m;e,w=np.hypot(kc,ks),np.arctan2(ks,kc);r1,v1=kep(a+b,Pi,e,np.radians(ii),np.radians(Om+dn),w,-np.pi/2-w)
    E,W=np.hypot(ec,es),np.arctan2(es,ec);M=np.radians(lam)-W+2*np.pi*(T-TMID)/Po;r2,v2=kep(a+b+c,Po,E,np.radians(io),np.radians(Om),W,true(M,E))
    g=a+b;A=-b/g*r1-c/(g+c)*r2;B=a/g*r1-c/(g+c)*r2;Cc=g/(g+c)*r2;VA=-b/g*v1-c/(g+c)*v2;VB=a/g*v1-c/(g+c)*v2;VC=g/(g+c)*v2;return np.r_[A,B,Cc,VA,VB,VC]
def run(m,s0,t,cyc,T=TE,n=128,P=PB):
    t=np.asarray(t,float)-T;cyc=np.asarray(cyc);g=((cyc//2)+(cyc%2)*PH)*P;g=g.astype(float).copy();o=np.zeros((len(t),18));se=np.zeros(len(g));z=np.zeros(len(g));lo=min(t.min(initial=0),g.min(initial=0))-2;hi=max(t.max(initial=0),g.max(initial=0))+2
    L.run(np.array(m,float),s0.astype(float).copy(),P/n,lo,hi,len(t),np.ascontiguousarray(t),o,len(g),g,se,z);return o,g+T+z*LT,se/RS
