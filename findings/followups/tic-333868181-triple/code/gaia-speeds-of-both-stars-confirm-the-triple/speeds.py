"""Both stars' Gaia speeds: plain two-star orbit (period and eclipse date from TESS), labels may be swapped, centre speed free or moving with the outer orbit."""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
def rv():
    r=pd.read_csv('d/a.EPOCH_PARAMETERS_RVS_DOUBLE');r['t']=r.obs_time_rv+r.obs_time_bary_corr/8.64e13-1802.5;return r
def nu(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
def mean(v,e):E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(v/2));return E-e*np.sin(E)
P,T0=15.61556,1746.9286
def G(t,ec,es,P=P,T0=T0):  # shape of the speed curve of star A (hidden behind star B at T0, the primary eclipse)
    e=np.hypot(ec,es);w=np.arctan2(es,ec);v=nu(2*np.pi*(t-T0)/P+mean((np.pi/2-w+np.pi)%(2*np.pi)-np.pi,e),e);return np.cos(v+w)+e*np.cos(w)
def outer(t,Pq=2511.8,e=.2514,w=np.nan,Tp=np.nan):return np.cos(nu(2*np.pi*(t-Tp)/Pq,e)+w)+e*np.cos(w)
if __name__=='__main__':
    r=rv();t=r.t.to_numpy();a,b=r.radial_velocity_primary.to_numpy(),r.radial_velocity_secondary.to_numpy();ea,eb=r.radial_velocity_primary_error.to_numpy(),r.radial_velocity_secondary_error.to_numpy()
    def asg(mA,mB):s=((a-mA)**2/ea**2+(b-mB)**2/eb**2)<((b-mA)**2/eb**2+(a-mB)**2/ea**2);return s
    def res(q,full=False):
        g=G(t,q[2],q[3]);mA=q[4]+q[0]*g;mB=q[4]-q[1]*g;s=asg(mA,mB);o=np.r_[np.where(s,a-mA,b-mA)/np.hypot(np.where(s,ea,eb),J),np.where(s,b-mB,a-mB)/np.hypot(np.where(s,eb,ea),J)];return (o,s,mA,mB) if full else o
    for J in(0.,2.):
        S=sorted((least_squares(res,[k,k2,ec,es,-35],loss='soft_l1',x_scale=[1,1,.02,.02,1]) for k in(50,60) for k2 in(50,60) for ec in(-.22,.22) for es in(-.1,0,.1)),key=lambda s:s.cost);s=S[0];C=np.linalg.inv(s.jac.T@s.jac)**1 if 0 else np.linalg.inv(s.jac.T@s.jac);print('added error',J,'KA KB ecosw esinw g',s.x.round(3),'+-',np.sqrt(np.diag(C)).round(3),'misfit',round(2*s.cost,1),'next',round(2*S[1].cost,1));o,sw,mA,mB=res(s.x,True)
    print(pd.DataFrame(dict(t=t,ph=((t-T0)/P)%1,a=a,b=b,ea=ea,eb=eb,sw=~sw,mA=mA,mB=mB,dA=np.where(sw,a,b)-mA,dB=np.where(sw,b,a)-mB)).round(2).to_string())
    K=s.x[0]+s.x[1];e=np.hypot(*s.x[2:4]);m=1.036149e-7*(1-e*e)**1.5*P*K**2;print('masses A %.3f B %.3f (sin i=1)'%(m*s.x[1],m*s.x[0]))
