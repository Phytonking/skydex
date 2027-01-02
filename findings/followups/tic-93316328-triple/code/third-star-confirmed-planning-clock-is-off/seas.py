"""Clock of the eclipses season by season from ASAS-SN, ZTF and Gaia: one curve shape per survey and filter, one free shift per stretch of nights."""
import sys,numpy as np,pandas as pd
P0=.51579012;T0=1683.6848;NF=14
def asas(b):
    s=pd.read_csv('d/asas.csv',comment='#');s=s[(s.band==b)&(s.detected==1)&(s.flux_err<.03*s.flux)&s.quality.isin([0,1,2,4,2048])]
    return s.bjd.to_numpy()-2457000,s.flux.to_numpy(),s.camera.to_numpy().astype(str)
def ztf():
    z=pd.read_csv('d/ztf_g.csv');z=z[(z.catflags==0)&(z.magerr<.05)];return z.hjd.to_numpy()-2457000+.0008,10**(-.4*(z.mag.to_numpy()-12)),z.oid.to_numpy().astype(str)
def gaia(b='g'):
    z=pd.read_csv('d/tic.EPOCH_PHOTOMETRY');t=z[b+'_obs_time'].to_numpy()-1802.5;f=z[b+'_flux'].to_numpy();k=np.isfinite(t+f)&(z[b+'_flux_over_error'].to_numpy()>50);return t[k],f[k]/np.median(f[k]),np.full(k.sum(),'G')
def four(ph,n=NF):
    a=2*np.pi*np.outer(ph,np.arange(1,n+1));return np.hstack([np.cos(a),np.sin(a)])
def fit(t,f,c,B,clock,it=8,nf=NF,mask=None):
    """returns shift (min) per block, template coefficients, residuals. B = block number of each reading"""
    nb=B.max()+1;sh=np.zeros(nb);f=f.copy();good=np.ones(len(t),bool);cb=np.unique([f'{a}{b}' for a,b in zip(c,B)],return_inverse=True)[1]
    for i in np.unique(cb):f[cb==i]/=np.median(f[cb==i])
    lg=np.log(f)
    for q in range(it):
        ph=((t-clock(t)-sh[B]/1440)/P0)%1;X=four(ph,nf);D=-four(ph,nf)
        n=np.arange(1,nf+1);a=2*np.pi*np.outer(ph,n)
        # level of each camera in each block as free numbers: take block means away from both sides
        def dm(M):
            M=np.atleast_2d(M.T).T.astype(float);w=good.astype(float);s=np.zeros((cb.max()+1,M.shape[1]));np.add.at(s,cb,M*w[:,None]);N=np.bincount(cb,w,cb.max()+1);return M-(s/np.maximum(N,1)[:,None])[cb]
        Y=dm(lg)[:,0];A=dm(X);co=np.linalg.lstsq(A[good],Y[good],rcond=None)[0];r=Y-A@co
        sc=1.48*np.median(abs(r[good]));good=abs(r)<4*sc
        d=(-np.sin(a)*n*2*np.pi)@co[:nf]+(np.cos(a)*n*2*np.pi)@co[nf:];d=-d/P0/1440 # change of log flux per minute of delay
        d=dm(d)[:,0];g2=good if mask is None else good&mask(ph)
        ds=np.array([(d*r)[g2&(B==b)].sum()/max((d*d)[g2&(B==b)].sum(),1e-9) for b in range(nb)]);sh+=ds-(ds.mean() if q<it-1 and mask is None else 0)*0
    return sh,co,r,good,d,sc
def blocks(t,gap=60,long=130):
    o=np.argsort(t);B=np.zeros(len(t),int);b=0;st=t[o[0]];la=st
    for i in o:
        if t[i]-la>gap or t[i]-st>long:b+=1;st=t[i]
        B[i]=b;la=t[i]
    return B
def err(t,r,good,d,B,n=300,seed=1):
    """scatter of the shift when whole nights are drawn again"""
    R=np.random.default_rng(seed);o=[]
    for b in range(B.max()+1):
        k=good&(B==b);ni=np.unique(np.floor(t[k]),return_inverse=True)[1];a=np.bincount(ni,(d*r)[k]);e=np.bincount(ni,(d*d)[k]);m=len(a);J=R.integers(0,m,(n,m));o.append(np.std(a[J].sum(1)/np.maximum(e[J].sum(1),1e-9)))
    return np.array(o)
if __name__=='__main__':
    clock=lambda t:T0;out=[]
    for nm,(t,f,c),lo in(('ASASSN_V',asas('V'),130),('ASASSN_g',asas('g'),130),('ZTF_g',ztf(),200),('Gaia_G',gaia(),300)):
        nf=NF if nm!='Gaia_G' else 8;B=blocks(t,60,lo);n=np.bincount(B);keep=n[B]>=(40 if nm!='Gaia_G' else 12);t,f,c,B=t[keep],f[keep],c[keep],np.unique(B[keep],return_inverse=True)[1]
        sh,co,r,g,d,sc=fit(t,f,c,B,clock,nf=nf);e=err(t,r,g,d,B)
        m1,*_=fit(t,f,c,B,clock,nf=nf,mask=lambda ph:abs((ph+.5)%1-.5)<.13);m2,*_=fit(t,f,c,B,clock,nf=nf,mask=lambda ph:abs(ph-.5)<.13)
        ph=np.linspace(0,1,2001);T=four(ph,nf)@co;i1=np.argmin(np.where(abs((ph+.5)%1-.5)<.1,T,9));p0=((ph[i1]+.5)%1-.5)*P0*1440
        print(nm,len(t),'noise %.4f'%sc,'deepest point of curve at %.2f min'%p0)
        for b in range(B.max()+1):
            k=B==b;out.append((nm,t[k].mean(),sh[b]+p0,e[b],m1[b]+p0,m2[b]+p0,k.sum()));print('  BTJD %7.1f n %4d shift %+6.2f +- %.2f  primary only %+6.2f secondary only %+6.2f'%(out[-1][1],k.sum(),*out[-1][2:6]))
    pd.DataFrame(out,columns='survey,btjd,shift_min,err_min,primary_min,secondary_min,n'.split(',')).to_csv('c_seas.csv',index=False,float_format='%.3f')
