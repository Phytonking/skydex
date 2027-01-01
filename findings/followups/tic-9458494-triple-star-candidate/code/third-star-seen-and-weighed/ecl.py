"""My own eclipse times of TIC 9458494: light of the pixels around the star; slow changes and the 0.353-d neighbour fitted together with the dip, one shape for all."""
import glob,numpy as np
from astropy.io import fits
from scipy.optimize import least_squares,minimize_scalar
from astropy.time import Time
P1,T1=6.0452442,4022.626774;PN=None;R=[]
def lc(s):
    h=fits.open(glob.glob(f'd/tc/{s}/*.fits')[0]);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['FLUX'],float);q=(d['QUALITY']==0)&np.isfinite(t)&np.isfinite(c).all((1,2));t,c,tc=t[q],c[q],np.array(d['TIMECORR'],float)[q]
    m=np.median(c,0);yy,xx=np.mgrid[:11,:11];n=np.hypot(yy-5,xx-5)<=2;y0,x0=np.unravel_index(np.argmax(np.where(n,m,-1e9)),m.shape);r=np.hypot(yy-y0,xx-x0);ap=r<=1.5;far=(r>3.5)&(m<=np.percentile(m[r>3.5],40));sk=np.median(c[:,far],1);f=(c[:,ap]-sk[:,None]).sum(1);g=abs(sk-np.median(sk))<6*1.48*np.median(abs(sk-np.median(sk)))+30
    # sun correction for the star itself instead of the middle of the chip
    import sunclock
    try:t2=t-tc+sunclock.corr(t-tc+2457000,73.78,-11.2825)
    except Exception as e:print('no clock',e);t2=t
    print('sector',s,'points',g.sum(),'clock change %.1f s'%(86400*np.median(t2-t)));return t2[g],f[g]/np.median(f[g])
def shape(x,w,i,cad):   # trapezoid, smeared over the exposure
    o=0
    for k in np.linspace(-.5,.5,7)[1:-1]*cad:o=o+np.clip((w/2-abs(x+k))/i,0,1)/5
    return o
S=(5,32,98,109,110);L={s:lc(s) for s in S}
def prep(s,w_,pn,nh=6,kn=1.5):
    t,f=L[s];o=[];g=np.r_[0,np.where(np.diff(t)>.5)[0]+1,len(t)]
    for a,b in zip(g[:-1],g[1:]):
        x,y=t[a:b],f[a:b]
        if len(x)<50 or np.ptp(x)<1.5:continue
        n=max(2,int(np.ptp(x)/kn)+2);u=2*(x-x[0])/np.ptp(x)-1;A=np.polynomial.legendre.legvander(u,n);H=[g_(2*np.pi*k*x/pn) for k in range(1,nh+1) for g_ in(np.cos,np.sin)];o.append((x,y,np.hstack([A,np.array(H).T]),np.median(np.diff(x))))
    return o
def times(w,i,pn,S_=S,**k):
    out=[]
    for s in S_:
        for x,y,A,cad in prep(s,w,pn,**k):
            E=[e for e in range(int((x[0]-T1)/P1)-1,int((x[-1]-T1)/P1)+2) if x[0]+.12<T1+e*P1<x[-1]-.12]
            if not E:continue
            keep=np.ones(len(x),bool)
            def R_(d,kp):
                B=np.hstack([A]+[-shape(x-T1-e*P1-z,w,i,cad)[:,None] for e,z in zip(E,d)])[kp];c=np.linalg.lstsq(B,y[kp],rcond=None)[0];return y[kp]-B@c,c
            d=np.zeros(len(E))
            for _ in range(3):
                q=least_squares(lambda z:R_(z*.01,keep)[0]*1e3,d/.01,diff_step=.02,x_scale=.3);d=q.x*.01;B=np.hstack([A]+[-shape(x-T1-e*P1-z,w,i,cad)[:,None] for e,z in zip(E,d)]);c=R_(d,keep)[1];r=y-B@c;sg=1.48*np.median(abs(r[keep]));keep=abs(r)<4*sg
            J=q.jac/1e3/.01;cov=np.linalg.inv(J.T@J)*(R_(d,keep)[0]**2).mean()
            for e,z,ez,dp in zip(E,d,np.sqrt(np.diag(cov)),c[-len(E):]):
                m=abs(x-T1-e*P1-z)<w/2
                if m.sum()*cad>.8*w:out.append((s,e,1440*z,1440*ez,dp,(keep&m).sum()/m.sum()))
    return np.array(out),None
def qual(w,i,pn):
    c=0
    for s in S:
        for x,y,A,cad in prep(s,w,pn):
            E=[e for e in range(int((x[0]-T1)/P1)-1,int((x[-1]-T1)/P1)+2) if x[0]-.1<T1+e*P1<x[-1]+.1];off={5:0,32:0,98:5,109:-7,110:-3}[s]/1440;B=np.hstack([A]+[-shape(x-T1-e*P1-off,w,i,cad)[:,None] for e in E]);r=y-B@np.linalg.lstsq(B,y,rcond=None)[0];k=abs(r)<4*1.48*np.median(abs(r));c+=(r[k]**2).sum()/np.median(abs(r))**2/2.2+2*(~k).sum()*8
    return c
if __name__=='__main__':
    pn=min((qual(.145,.05,p),p) for p in np.linspace(.3528,.3542,57))[1];w,i=min((qual(w,i,pn),w,i) for w in np.arange(.12,.18,.006) for i in(.015,.03,.045,.06,.07))[1:];print('neighbour period %.5f, dip length %.3f d, edge %.3f'%(pn,w,i))
    Z,_=times(w,i,pn);np.save('ecl.npy',Z)
    for r in Z:print('S%d cycle %d %.2f +- %.2f min depth %.2f%% kept %.2f'%(r[0],r[1],r[2],r[3],100*r[4],r[5]))
    for n,k in(('chosen',{}),('no neighbour',dict(nh=1)),('stiffer trend',dict(kn=3.))):
        q,_=times(w,i,pn,**k);print(n,' '.join('S%d %.1f+-%.1f'%(s,np.average(q[q[:,0]==s,2],weights=q[q[:,0]==s,3]**-2),max((q[q[:,0]==s,3]**-2).sum()**-.5,q[q[:,0]==s,2].std()/np.sqrt((q[:,0]==s).sum()))) for s in S))
