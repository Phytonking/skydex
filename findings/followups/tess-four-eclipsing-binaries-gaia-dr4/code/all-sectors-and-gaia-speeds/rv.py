"""TIC 272384235: does one orbit explain both Gaia's speeds and the single TESS eclipse (middle BTJD 3779.2007)?"""
import csv,sys,numpy as np
from scipy.optimize import least_squares
def load(n):
    o=[]
    for r in csv.DictReader(open(f'd/{n}.EPOCH_PARAMETERS_RVS_SINGLE')):
        if r['radial_velocity'] and r['rv_validity_flag'].lower()=='true':o.append((float(r['obs_time_rv'])-1802.5,float(r['radial_velocity']),float(r['radial_velocity_error'])))
    return np.array(sorted(o))
def kep(M,e):
    M=np.mod(M,2*np.pi);E=M+e*np.sin(M)
    for _ in range(30):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2))
def rv(p,t):P,T,h,k,K,g=p;e=np.hypot(h,k);w=np.arctan2(k,h);f=kep(2*np.pi*(t-T)/P,e);return g+K*(np.cos(f+w)+e*np.cos(w))
def conj(p,second=False):
    P,T,h,k=p[:4];e=np.hypot(h,k);w=np.arctan2(k,h);f=(np.pi/2 if not second else -np.pi/2)-w;E=2*np.arctan2((1-e)**.5*np.sin(f/2),(1+e)**.5*np.cos(f/2));return T+P*(E-e*np.sin(E))/2/np.pi
if __name__=='__main__':
    D=load('b');print(len(D),'speeds');[print('%.2f %.1f +- %.1f'%tuple(x)) for x in D]
    t,v,s=D.T;TE=3779.2007
    def run(mode,P0):
        best=None
        for T in np.arange(0,P0,P0/8):
            for w in np.arange(0,2*np.pi,np.pi/3):
                f=lambda p:np.r_[(rv(p,t)-v)/s,max(0,np.hypot(p[2],p[3])-.9)*1e3,(0 if mode is None else (((conj(p,mode==2)-TE+P0/2)%p[0]-p[0]/2+(0))/.01))]
                def g(p):
                    q=f(p)
                    if mode is not None:c=conj(p,mode==2);q[-1]=(c-TE-p[0]*np.round((c-TE)/p[0]))/.01
                    return q
                r=least_squares(g,[P0,1300+T,.3*np.cos(w),.3*np.sin(w),15,-17],x_scale=[.01,1,.1,.1,1,1],max_nfev=200)
                if best is None or r.cost<best.cost:best=r
        return best
    for lab,m in(('no eclipse used',None),('companion in front at the eclipse',1),('companion behind at the eclipse',2)):
        r=run(m,31.96);p=r.x;c=np.linalg.inv(r.jac.T@r.jac);print(lab,'misfit %.1f'%(2*r.cost),'P %.4f+-%.4f K %.1f+-%.1f e %.2f w %.0f'%(p[0],c[0,0]**.5,p[4],c[4,4]**.5,np.hypot(p[2],p[3]),np.degrees(np.arctan2(p[3],p[2]))%360),'| companion in front nearest to eclipse: %+.2f d; behind: %+.2f d'%tuple((conj(p,z)-TE+p[0]/2)%p[0]-p[0]/2 for z in(0,1)))
