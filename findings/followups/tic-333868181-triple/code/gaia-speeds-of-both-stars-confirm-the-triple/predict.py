"""The finding's 1,272 posterior draws against the 38 Gaia speeds they never saw. One free number: the speed of the whole system."""
import numpy as np,pandas as pd,json
import nb;from speeds import rv
r=rv();t=r.t.to_numpy();a,b=r.radial_velocity_primary.to_numpy(),r.radial_velocity_secondary.to_numpy();ea,eb=r.radial_velocity_primary_error.to_numpy(),r.radial_velocity_secondary_error.to_numpy()
ec=pd.read_csv('entry/eclipses.csv').sort_values('halfcycle');cy=ec.halfcycle.to_numpy();sec=cy%2
bl=abs(a-b)<56;print('visits',len(t),'with lines closer than 56 km/s (blended)',int(bl.sum()));weak=(ea>2.5);ok=~bl&~weak;print('weak',int(weak.sum()),'kept',int(ok.sum()))
def draw(d,n=128):
    q=(d.M_A,d.M_B,d.M_C);e=d.sqe_cosw**2+d.sqe_sinw**2;se=e**.5;x=np.pi*(.5-nb.PH)/2
    for _ in range(6):R=np.sqrt(1-x*x);x-=(np.arcsin(x)+x*R-np.pi*(.5-nb.PH))/(2*R)
    kc=x*np.sqrt(1-d.esinw_in**2);return q,nb.start(q,nb.PB,kc,d.esinw_in,d.i_in,d.dnode,np.exp(d.lnP_out),d.sqe_cosw*se,d.sqe_sinw*se,d.lambda_mid,d.i_out,(d.Omega_fold))
def speeds(o,w=(1,1)):return o[:,11]*nb.AUD,o[:,14]*nb.AUD
def match(vA,vB,g,k,J):
    A,B=vA+g,vB+g;s=((a-A)**2+(b-B)**2)<((b-A)**2+(a-B)**2);x=np.where(s,a-A,b-A)/np.hypot(np.where(s,ea,eb),J);y=np.where(s,b-B,a-B)/np.hypot(np.where(s,eb,ea),J);return np.r_[x[k],y[k]]
if __name__=='__main__':
    D=pd.concat([pd.read_csv('entry/draws0.csv'),pd.read_csv('entry/draws1.csv')]);print('draws',len(D));gs=np.arange(-45,-20,.1);out=[]
    for i,(_,d) in enumerate(D.iterrows()):
        q,s0=draw(d);o,mid,sep=nb.run(q,s0,t,cy)
        if i==0:
            o2,m2,_=nb.run(q,s0,t,cy,n=512);print('step check: eclipse times differ by %.4f s, speeds by %.5f km/s'%(abs(mid-m2).max()*86400,abs(o[:,11]-o2[:,11]).max()*nb.AUD))
        X=np.c_[np.ones(len(cy)),cy//2+sec*nb.PH,sec];w=1/ec.t_err_d.to_numpy();y=ec.t_mid_btjd.to_numpy()-mid;c=np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0];rm=np.std(y-X@c)*86400
        vA,vB=speeds(o);z=[np.sum(match(vA,vB,g,ok,2.)**2) for g in gs];g=gs[np.argmin(z)];out.append([rm,min(z),g,d.M_A,d.M_B,d.M_C,d.esinw_in,d.node])
    o=np.array(out);print('eclipse times with our code: scatter (s) median %.1f, 16-84%% %.1f to %.1f'%tuple(np.percentile(o[:,0],[50,16,84])));print('misfit of %d speeds (added error 2 km/s): best %.0f, 1%% %.0f median %.0f worst %.0f'%(2*ok.sum(),*np.percentile(o[:,1],[0,1,50,100])))
    for i in np.argsort(o[:,1])[:5]:print('  best draws: misfit %.0f system speed %.1f masses %.3f %.3f %.3f e sin w %.3f'%tuple(o[i,1:7]))
    np.savetxt('c_predict.csv',o,delimiter=',',fmt='%.5g')
