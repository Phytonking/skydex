"""Three stars in all Gaia spectra at once. The three-body model gives the pattern of the speeds; free: how large they are. Masses go with the third power."""
import csv,glob,sys,os,json,numpy as np,nb
from scipy.optimize import least_squares
from multiprocessing import Pool
C0=299792.458; LN=(8500.35,8544.44,8664.52); KM=1731.45684
def load():
    I={r['transit_id']:float(r['obs_time_rv'])-1802.5 for r in csv.DictReader(open('d/rvs.csv')) if r['obs_time_rv'] not in('','NaN')}; o=[]
    for f in sorted(glob.glob('d/sp/*.csv')):
        R=list(csv.DictReader(open(f))); tr=R[0]['transit_id']
        if tr not in I: continue
        a=np.array([(float(r['wavelength'])*10,float(r['flux']),float(r['flux_error'])) for r in R if r['flux'] and r['flux_error']]); a=a[np.isfinite(a).all(1)&(a[:,2]>0)&(a[:,0]>8475)&(a[:,0]<8690)]
        if len(a)<300: continue
        r=a[:,1]/np.median(a[:,1]); q=np.abs(r-np.median(r))<7*1.4826*np.median(np.abs(r-np.median(r))); o.append((I[tr],a[q]))
    return sorted(o,key=lambda v:v[0])
D=load(); T=np.array([d[0] for d in D]); W=[d[1][:,0] for d in D]; Y=[d[1][:,1]/np.median(d[1][:,1]) for d in D]; E=[d[1][:,2]/np.median(d[1][:,1]) for d in D]; B=[np.vander((w-8580)/110,4) for w in W]; ALL=np.arange(len(T))
CH=np.array([np.median(np.abs(np.diff(y/e)))*1.4826/1.414 for y,e in zip(Y,E)])
if os.path.exists('d/orb.npz'): z=np.load('d/orb.npz'); m0,VZ=z['m'],z['v']
else: m0,S=nb.run(nb.Q,lo=min(T)-1,hi=4200.); VZ=-S(T,1)[:,[2,5,8]]*KM; np.savez('d/orb.npz',m=m0,v=VZ)
def parts(V): c=(m0[0]*V[:,0]+m0[1]*V[:,1])/(m0[0]+m0[1]); return V[:,0]-c,V[:,1]-c,c,V[:,2]
def prof(w,v,A,s,h,g):
    o=0
    for l,a in zip(LN,A): x=(w/(l*(1+v/C0))-1)*C0; o=o+a*((1-h)*np.exp(-.5*(x/s)**2)+h/(1+(x/g)**2))
    return o
# scales: star A, star B, pair, star C; system speed; 3 strengths; share B, share C; widths A B C; wing share, wing width
P0=np.array([1,1,1,1,-26.4,.5,.7,.6,.2,.11,15,15,15,.4,60.]); XS=np.array([.05,.05,.05,.05,1,.1,.1,.1,.03,.03,3,3,3,.1,10]); LO=np.array([-5,-5,-5,-5,-90,.02,.02,.02,0,0,4,4,4,0,15.]); HI=np.array([5,5,5,5,40,2,2,2,.6,.6,50,50,50,.9,300])
def vel(p,V): a,b,c,d=parts(V); return p[4]+p[0]*a+p[2]*c,p[4]+p[1]*b+p[2]*c,p[4]+p[3]*d
def model(p,i,v): A=p[5:8]; return (1-p[8]-p[9])*prof(W[i],v[0][i],A,p[10],p[13],p[14])+p[8]*prof(W[i],v[1][i],A,p[11],p[13],p[14])+p[9]*prof(W[i],v[2][i],A,p[12],p[13],p[14])
def res(p,V,idx,Y=Y):
    v=vel(p,V); o=[]
    for i in idx: w=1/E[i]; X=B[i]*(1-model(p,i,v))[:,None]*w[:,None]; y=Y[i]*w; o.append(y-X@np.linalg.lstsq(X,y,rcond=None)[0])
    return np.concatenate(o)
def ex(q,one): return np.r_[q[0],q[0],q[0],q[0],q[1:]] if one else q
def fit(p,V=VZ,idx=ALL,Y=Y,one=False,n=25,fix=()):
    k=np.array([j for j in range(15) if j not in fix and not(one and j in(1,2,3))]); p=p.copy()
    def f(q): z=p.copy(); z[k]=q; z[:4]=z[0] if one else z[:4]; return res(z,V,idx,Y)
    r=least_squares(f,np.clip(p[k],LO[k]+1e-6,HI[k]-1e-6),bounds=(LO[k],HI[k]),x_scale=XS[k],loss='soft_l1',f_scale=3,max_nfev=n); z=p.copy(); z[k]=r.x; z[:4]=z[0] if one else z[:4]; return 2*r.cost,z
def job(a): name,p,kw=a; return name,*fit(p,**kw)
if __name__=='__main__':
    print('spectra %d, points %d, noise/given error %.2f, signal/noise %.1f'%(len(T),sum(map(len,Y)),np.median(CH),np.median([np.median(1/(e*CH[i])) for i,e in enumerate(E)])))
    a,b,c,d=parts(VZ); print('speed ranges for a 2-Sun pair: A %.0f to %.0f, B %.0f to %.0f, pair %.0f to %.0f, C %.0f to %.0f'%(a.min(),a.max(),b.min(),b.max(),c.min(),c.max(),d.min(),d.max()))
    J=[('one scale',P0*np.r_[s,s,s,s,np.ones(11)],dict(one=True)) for s in (.8,1,1.2)]
    z=P0.copy(); z[:4]=0; J+=[('no motion',z,dict(fix=(0,1,2,3))),('four scales',P0,{}),('four scales',P0*np.r_[.8,1.2,1.1,.8,np.ones(11)],{}),('mirror',P0*np.r_[-1,-1,-1,-1,np.ones(11)],dict(one=True))]
    y=P0.copy(); y[9]=0; J+=[('without star C',y,dict(one=True,fix=(9,12)))]; y=P0.copy(); y[8:10]=0; J+=[('only star A',y,dict(one=True,fix=(8,9,11,12)))]
    with Pool(9) as pl: R=pl.map(job,J,chunksize=1)
    for n,c,p in R: print('%-15s %.1f'%(n,c),np.round(p,3),'pair mass %.2f'%(2*abs(p[0])**3) if n=='one scale' else '')
    np.save('d/one.npy',min((r for r in R if r[0]=='one scale'),key=lambda r:r[1])[2]); np.save('d/four.npy',min((r for r in R if r[0]=='four scales'),key=lambda r:r[1])[2])
