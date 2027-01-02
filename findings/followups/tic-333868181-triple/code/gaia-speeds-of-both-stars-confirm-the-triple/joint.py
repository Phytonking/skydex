"""One three-body fit to eclipse times, Gaia speeds and Gaia positions. Nothing is assumed about masses or light. Switches show what each data set says."""
import numpy as np,pandas as pd,sys,os,multiprocessing as mp
from scipy.optimize import least_squares
import nb,ap;from speeds import rv
NM='mA mB mC Pin ecosw esinw i_in dnode Pout eco eso lam i_out Om V0 dT'.split()
X0=np.array([.724,.775,.226,15.615375,-.2195,-.10,92.,2.,2510.,-.13,-.215,173.,71.4,287.,-32.6,0.]);SC=np.array([.02,.02,.01,1e-4,1e-3,.01,1,2,10,.01,.01,2,.5,1,.5,1e-3])
class Data:
    def __init__(s,J=1.5,speeds='table'):
        e=pd.read_csv('entry/eclipses.csv').sort_values('halfcycle');s.cy=e.halfcycle.to_numpy();s.tm=e.t_mid_btjd.to_numpy();s.te=e.t_err_d.to_numpy()
        if speeds=='table':
            r=rv();a,b=r.radial_velocity_primary.to_numpy(),r.radial_velocity_secondary.to_numpy();ea,eb=r.radial_velocity_primary_error.to_numpy(),r.radial_velocity_secondary_error.to_numpy();k=(abs(a-b)>56)&(ea<2.5);s.tv=r.t.to_numpy()[k];s.v=np.c_[a,b][k];s.ve=np.hypot(np.c_[ea,eb][k],J);s.free=True
        else:
            d=np.genfromtxt(speeds,delimiter=',',names=True);s.tv=d['t'];s.v=np.c_[d['vA'],d['vB']];s.ve=np.hypot(np.c_[d['eA'],d['eB']],J);s.free=False
        k=np.loadtxt('c_again.csv',delimiter=',')[:,:3];s.K0=np.array([49.75,49.02,.146]);s.KL=np.linalg.cholesky(np.linalg.inv(np.cov(k.T))).T
        D=ap.load('a');s.tg=(D[:,0]+7.5)*365.25-1802.5;s.su,s.cu,s.pf=np.sin(D[:,1]),np.cos(D[:,1]),D[:,2];s.y=D[:,3];s.ye=np.hypot(D[:,4],.035);yr=D[:,0];s.X=np.c_[s.su,s.cu,s.su*yr,s.cu*yr]
        s.t=np.r_[s.tv,s.tg]
def model(q,D,n=128):
    m=q[:3];s0=nb.start(m,q[3],q[4],q[5],q[6],q[7],q[8],q[9],q[10],q[11],q[12],q[13]);return nb.run(m,s0,D.t-q[15],D.cy,n=n)
def res(q,D,use='TVS',full=False,n=128):
    if min(q[0],q[1])<.05 or q[2]<0 or q[8]<500 or np.hypot(q[9],q[10])>.9 or np.hypot(q[4],q[5])>.9:return np.full(sum(dict(T=len(D.tm),V=D.v.size if D.free else int(np.isfinite(D.v).sum()),S=len(D.tg),K=3)[k] for k in use),1e3)
    o,mid,sep=model(q,D,n);nv=len(D.tv);R={}
    R['T']=(D.tm-mid-q[15])/D.te
    if not np.isfinite(R['T']).all():R['T']=np.full(len(D.tm),1e3)
    V=o[:nv,[11,14]]*nb.AUD+q[14]
    if D.free:
        d1=(D.v-V)/D.ve;d2=(D.v-V[:,::-1])/D.ve;s=(d1**2).sum(1)<(d2**2).sum(1);R['V']=np.where(s[:,None],d1,d2[:,::1]).ravel()
    else:R['V']=((D.v-V)/D.ve)[np.isfinite(D.v)]
    if 'S' in use or full:
        g=o[nv:];lA,lB=q[0]**4,q[1]**4;f=lB/(lA+lB);N=(1-f)*g[:,0]+f*g[:,3];E=(1-f)*g[:,1]+f*g[:,4];NC,EC=g[:,6],g[:,7];sky=D.cu*N+D.su*E;A=np.c_[D.X,D.pf+sky]  # third star dark
        w=1/D.ye;c=np.linalg.lstsq(A*w[:,None],D.y*w,rcond=None)[0];R['S']=(D.y-A@c)*w
    else:c=None
    if 'K' in use or full:  # swings from the raw spectra, with their errors
        n_=2*np.pi/q[3];e2=q[4]**2+q[5]**2;a=(nb.GG*(q[0]+q[1])/n_**2)**(1/3);k0=n_*a/np.sqrt(1-e2)*nb.AUD*np.sin(np.radians(q[6]))/(q[0]+q[1]);R['K']=D.KL@(np.array([k0*q[1],k0*q[0],-q[5]])-D.K0)
    x=np.concatenate([R[k] for k in use])
    return (x,R,o,sep,c) if full else x
def fit(D,x0=X0,use='TVS',hold={},n=128):
    j=[i for i in range(len(NM)) if NM[i] not in hold];b=np.array(x0,float)
    for k,v in hold.items():b[NM.index(k)]=v
    c0=b[j].copy()
    def f(z):q=b.copy();q[j]=c0+(z-100)*SC[j];return np.r_[res(q,D,use,n=n),(q[6]-90)/4,(q[7])/60]
    for _ in range(2):r=least_squares(f,np.full(len(j),100.),diff_step=1e-4,max_nfev=40,x_scale=1.);c0=c0+(r.x-100)*SC[j]
    b[j]=c0;r.jac=r.jac/SC[j];return b,2*r.cost,r,j
def align(q,D):
    q=np.array(q,float);se=D.cy%2;n=D.cy//2+se*nb.PH
    for _ in range(6):
        _,mid,_=model(q,D);c=np.linalg.lstsq(np.c_[np.ones(len(n)),n,se],D.tm-mid-q[15],rcond=None)[0];q[15]+=c[0];q[3]+=c[1];q[4]-=c[2]*np.pi/2/nb.PB
    return q
def show(t,q,c,D):
    _,R,o,sep,l=res(q,D,full=True);ei=np.hypot(q[4],q[5]);print('%-34s misfit %.1f | times %.1f/%d speeds %.1f/%d sky %.1f/%d | scatter %.1f s'%(t,c,(R['T']**2).sum(),len(R['T']),(R['V']**2).sum(),len(R['V']),(R['S']**2).sum(),len(R['S']),np.std(R['T']*D.te)*86400),'|',' '.join('%s %.5g'%z for z in zip(NM,q)),'| e_in %.4f parallax %.3f'%(ei,l[4]),flush=True)
def starts(D,n=3):
    import predict;d=pd.concat([pd.read_csv('entry/draws0.csv'),pd.read_csv('entry/draws1.csv')]).reset_index(drop=True);o=np.loadtxt('c_predict.csv',delimiter=',');L=[]
    for i in np.argsort(o[:,1])[:n]:
        x=d.loc[i];se=(x.sqe_cosw**2+x.sqe_sinw**2)**.5;L.append([x.M_A,x.M_B,x.M_C,nb.PB,-.2195,x.esinw_in,x.i_in,x.dnode,np.exp(x.lnP_out),x.sqe_cosw*se,x.sqe_sinw*se,x.lambda_mid,x.i_out,x.Omega_fold,o[i,2],0.])
    return L
def job(a):
    t,use,hold,x0=a;D=Data();x0=np.array(x0)
    for k,v in hold.items():x0[NM.index(k)]=v
    q,c,r,j=fit(D,align(x0,D),use,hold);e=np.zeros(len(q));e[j]=np.sqrt(np.diag(np.linalg.pinv(r.jac.T@r.jac)));return t,q,c,e
if __name__=='__main__':
    D=Data();q,c,r,j=min((fit(D,align(x,D)) for x in starts(D)),key=lambda z:z[1]);print('speeds',D.v.size,'passes',len(D.tg));show('everything',q,c,D);C=np.linalg.inv(r.jac.T@r.jac);e=np.sqrt(np.diag(C))
    for k,a,b in zip(NM,q,e):print('   %-7s %.5f +- %.5f'%(k,a,b))
    L=[('times + speeds, no positions','TV',{},q),('times + positions, no speeds','TS',{},q),('times + positions + raw spectra','TSK',{},q),('no third star','TVS',dict(mC=1e-6),q),('speeds + times, outer period 2000','TVS',dict(Pout=2000.),q),('relative tilt 0','TVS',dict(dnode=0.),q)]
    with mp.Pool(6) as p:
        for t,x,c,e in p.imap(job,L):show(t,x,c,D);print('      errors: masses %.3f %.3f %.3f e sin w %.3f i_in %.2f dnode %.2f Pout %.1f i_out %.2f'%tuple(e[[0,1,2,5,6,7,8,12]]))
    np.savetxt('c_joint.csv',[q],delimiter=',')
    # eclipses to come: solutions drawn from the fit's own error matrix
    R=np.random.default_rng(3);S=q+R.multivariate_normal(np.zeros(len(q)),C,60);n=np.array([171,172,182,183,193,194,205,206,217,218,229,230]);cy=np.sort(np.r_[2*n,2*n+1]);f=lambda x:nb.run(x[:3],nb.start(x[:3],*x[3:14]),np.array([0.]),cy)[1]+x[15];m=f(q)
    s=[]
    for x in S:
        x=align(x,D);s.append(f(x))
    s=np.std(s,0);F=pd.read_csv('entry/forecast.csv').set_index('cycle').map_btjd
    from astropy.time import Time
    for c,a,b in zip(cy,m,s):print('eclipse %d %s BTJD %.4f +- %.1f s  %s'%(c//2,'secondary' if c%2 else 'primary',a,b*86400,Time(a+2457000,format='jd').iso[:16]),'' if c%2 else 'minus finding %.0f s'%((a-F.get(c//2,np.nan))*86400))
