"""Gaia speeds of TIC 256563947 on the 15.68-day clock: oval orbit, with and without drift. In visits with both stars' lines blended the single speed is pulled off, so misses are down-weighted."""
import csv,numpy as np
from scipy.optimize import minimize
R=[r for r in csv.DictReader(open('d/tic/single.csv')) if r['rv_validity_flag']=='true'];t=np.array([float(r['obs_time_rv']) for r in R])-1802.5;v=np.array([float(r['radial_velocity']) for r in R]);e=np.array([float(r['radial_velocity_error']) for r in R]);P0,T0=15.681331,1691.02179
def nu(M,ec):
    E=M+ec*np.sin(M)
    for _ in range(40):E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2))
def mod(q,t):
    ec,w=np.hypot(q[0],q[1]),np.arctan2(q[1],q[0]);f=np.pi/2-w;Ec=2*np.arctan2(np.sqrt(1-ec)*np.sin(f/2),np.sqrt(1+ec)*np.cos(f/2));Mc=Ec-ec*np.sin(Ec);n=nu((Mc+2*np.pi*(t-T0)/P0+np.pi)%(2*np.pi)-np.pi,ec);return q[3]+q[2]*(np.cos(n+w)+ec*np.cos(w))+(q[4]*(t-950)/1000 if len(q)>4 else 0)
def cost(q):
    if np.hypot(q[0],q[1])>.85:return 1e9
    r=(v-mod(q,t))/np.hypot(e,4);return (2*(np.sqrt(1+r*r/2)-1)*2).sum()
def sec(q):
    ec,w=np.hypot(q[0],q[1]),np.arctan2(q[1],q[0]);M=[]
    for f in(np.pi/2-w,-np.pi/2-w):E=2*np.arctan2(np.sqrt(1-ec)*np.sin(f/2),np.sqrt(1+ec)*np.cos(f/2));M.append(E-ec*np.sin(E))
    return ((M[1]-M[0])/2/np.pi)%1
if __name__=='__main__':
    for d in(0,1):
        b=None
        for ec in(.1,.35,.6):
            for w in np.arange(0,6.2,.8):
                for K in(60.,):
                    r=minimize(cost,[ec*np.cos(w),ec*np.sin(w),K,-20]+[0]*d,method='Nelder-Mead',options=dict(maxiter=3000,adaptive=True))
                    if b is None or r.fun<b.fun:b=r
        q=b.x;print('drift' if d else 'plain','cost %.1f e %.3f w %.0f K %.1f mean %.1f'%(b.fun,np.hypot(q[0],q[1]),np.degrees(np.arctan2(q[1],q[0]))%360,q[2],q[3]),q[4:],'second eclipse expected at phase %.3f'%sec(q))
    r=v-mod(q,t);ph=((t-T0)/P0)%1;print(' '.join('%.3f:%+.0f(%+.0f)'%(ph[i],v[i],r[i]) for i in np.argsort(ph)))
