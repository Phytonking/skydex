"""Eclipse times in TESS against the 566-day orbit of Gaia DR4. w as in the speeds: +1 near and far side as listed, -1 swapped. Also the times listed in the entry."""
import numpy as np,pickle,csv
from scipy.optimize import least_squares,minimize_scalar
G=dict(P=(565.965,3.061),e=(.2414,.0703),w=(np.radians(320.430),np.radians(17.341)),Tp=(-208.825+936.875,25.716),a=(.34158/.60071,.0275),i=(102.218,2.419))
m=[G[k][0] for k in('P','e','w','Tp','a','i')];sg=[G[k][1] for k in('P','e','w','Tp','a','i')]
AU=499.005/60
def path(t,p):
    P,e,w,Tp,a,i=p;M=2*np.pi*(((t-Tp)/P+.5)%1-.5);E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return AU*a*np.sin(np.radians(i))*(1-e*e)/(1+e*np.cos(nu))*np.sin(nu+w)
def lin(t,E,y,s,f):
    """start, period and optional factor on the path by least squares"""
    A=np.c_[np.ones(len(E)),(E-180)/180]+0.;A=A if f is None else np.c_[A,f];B=A/s[:,None];c=np.linalg.lstsq(B,y/s,rcond=None)[0];C=np.linalg.inv(B.T@B);return c,C,(((y-A@c)/s)**2).sum(),y-A@c
def go(name,t,E,y,sec,sig):
    print('\n==',name,len(t),'eclipses; error taken %.2f min each'%sig);s=np.full(len(t),sig);x=path(t,m)
    c0=lin(t,E,y,s,None);print('no outer orbit: chi2 %.1f, scatter %.2f min'%(c0[2],c0[3].std()))
    for k in(1,-1):q=lin(t,E,y-k*x,s,None);print('Gaia orbit as %s: chi2 %.1f, scatter %.2f min'%('listed' if k==1 else 'swapped',q[2],q[3].std()))
    q=lin(t,E,y,s,x);print('free factor: w = %+.2f (formal +-%.2f), chi2 %.1f, scatter %.2f min'%(q[0][2],q[1][2,2]**.5,q[2],q[3].std()))
    US=np.unique(sec);W=[lin(t[sec!=u],E[sec!=u],y[sec!=u],s[sec!=u],x[sec!=u])[0][2] for u in US];print('  leaving out one sector:',dict(zip(US.tolist(),np.round(W,2).tolist())))
    R=np.random.default_rng(1);B=[]
    while len(B)<2000:
        z=(np.array(m)+R.normal(size=6)*sg);
        if 0<z[1]<.8:B.append(lin(t,E,y,s,path(t,z))[0][2])
    B=np.array(B);print('  Gaia values varied within their errors: w median %.2f, 16-84%% %.2f to %.2f; above 0 in %d of 2000'%(np.median(B),*np.percentile(B,[16,84]),(B>0).sum()))
    for k in(1,-1):
        best=None
        for dw in(-.4,0,.4):
            f=lambda z:np.r_[lin(t,E,y-k*path(t,z),s,None)[3]/s,(z-m)/sg];r=least_squares(f,np.array(m)+np.array([0,0,dw,0,0,0]),x_scale=sg,bounds=([500,0,0,400,0,80],[640,.8,9,1100,3,125]))
            if best is None or r.cost<best.cost:best=r
        r=best;d=(r.fun[:-6]**2).sum();z=r.x;print('orbit free within Gaia errors, %s: chi2 data %.1f + Gaia %.1f; scatter %.2f min; P %.1f e %.3f w %.0f Tp %.0f a %.3f i %.1f'%('listed' if k==1 else 'swapped',d,(r.fun[-6:]**2).sum(),(r.fun[:-6]*sig).std(),z[0],z[1],np.degrees(z[2]),z[3],z[4],z[5]))
        if k==-1:keep=z
    return keep
if __name__=='__main__':
    R=dict(pickle.load(open('ecl.pkl','rb')));O=lambda ph,r:np.array([x[:4] for x in R[(ph,r)][0]])
    for r in(1.5,2.5):
        a=O(0,r);z=go('mine, main eclipses, aperture %.1f'%r,a[:,1],a[:,2],a[:,3],a[:,0].astype(int),.4)
        if r==1.5:np.save('orb.npy',z)
    b=O(.5,1.5);go('mine, second eclipses',b[:,1],b[:,2],b[:,3],b[:,0].astype(int),3.)
    e=[x for x in csv.DictReader(open('entry/tess_eclipse_times.csv')) if x['star'].startswith('V0654') and x['eclipse']=='main'];E=np.array([int(x['cycle']) for x in e]);T=np.array([float(x['mjd_barycentric_tdb']) for x in e])-56999.5;S=np.array([int(x['sector']) for x in e]);go("the entry's times, main eclipses",T,E,(T-1779.8134-E*4.942122)*1440,S,.4)
    k={(int(x[0]),int(x[2])):x[3] for x in O(0,1.5)};d=[((t-1779.8134-c*4.942122)*1440-k[(s,c)]) for s,c,t in zip(S,E,T) if (s,c) in k];print("\nentry's times minus mine: %d eclipses, mean %.2f, scatter %.2f min"%(len(d),np.mean(d),np.std(d)))
