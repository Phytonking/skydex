"""Eclipse lateness by year from ZTF and Gaia (eclipse shape from TESS), then the delay of the wide orbit against its tilt."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from eph import data as ztf
from lc import P,T0
from mid import shape
import astro
A_,B_=[float(x) for x in open('mid.txt').readline().replace('flat half','|').split('|')[1].replace('h, total half','').replace('h','').split()]
def gaia():
    o={}
    for b in('g','bp','rp'):
        x=[(float(r[b+'_obs_time'])-1802.5,float(r[b+'_flux']),float(r[b+'_flux_error'])) for r in csv.DictReader(open('d/phot.csv')) if r[b+'_flux'] and r[b+'_flux_error']];x=np.array(x);m=np.median(x[:,1]);o['G_'+b]=(x[:,0],x[:,1]/m,np.hypot(x[:,2]/m,.004))
    return o
def prep():
    D=[]
    for b,(t,f,e) in {**ztf(),**gaia()}.items():
        E=np.round((t-T0)/P);h=(t-T0-E*P)*24;k=abs(h)<5
        out=abs(h)>2.;z=np.median(f[out]);sd=1.48*np.median(abs(f[out]-z));D.append((b,t,h,f/z,np.maximum(e,sd)))
    return D
def late(D,sel,rng=None):
    """one lateness [min] for the chosen dates, depth per band from all dates"""
    def res(c):
        o=[]
        for (b,t,h,f,e) in D:
            k=sel(b,t)&(abs(h)<5)
            if k.sum():o.append((f[k]-1+DEP[b]*shape(h[k]-c[0]/60,A_,B_))/e[k])
        return np.concatenate(o)
    r=least_squares(res,[0.],loss='soft_l1',f_scale=2.,diff_step=1e-2,x_scale=1.);J=r.jac[:,0];return r.x[0],(J@J)**-.5*max(1,np.sqrt(np.mean(np.minimum(r.fun**2,9)))),len(r.fun)
def table():
    global DEP;D=prep();DEP={}
    for b,t,h,f,e in D:k=abs(h)<5;s=shape(h[k],A_,B_);DEP[b]=((1-f[k])*s/e[k]**2).sum()/(s*s/e[k]**2).sum()
    R=[]
    for n,ok,ed in(('ZTF',lambda b:b[0]=='z',[1200,1500,1860,2225,2590,2955,3320,3700,4100]),('Gaia',lambda b:b[0]=='G',[-150,460,1100,1900])):
        for a,c in zip(ed,ed[1:]):
            sel=lambda b,t:(t>a)&(t<c)&ok(b);tt=np.concatenate([t[sel(b,t)&(abs(h)<1.6)&(abs(h)>.1)] for b,t,h,f,e in D])
            if len(tt)<3:continue
            l,er,m=late(D,sel);np.isfinite(er) and R.append((n,tt.mean(),l,er,len(tt)))
    for L in open('mid.txt').read().split('light from')[1].split('\n')[1:]:
        if 'sector' in L:q=L.split();R.append(('TESS '+q[1],float(q[3]),float(q[q.index('mean')+1]),float(q[q.index('mean')+3]),9))
    return R
def delay(x,inc,t):
    """minutes the eclipses come late for the photocentre orbit x at tilt inc (third star dark; w from positions)"""
    Pw,e,Tp,a,w,O=x;X,Z=astro.kep(t+1802.5,Pw,e,Tp);return a/1.55*np.sin(inc)*499.005/60*(X*np.sin(w)+Z*np.cos(w))
if __name__=='__main__':
    R=table();print('depth by band',{k:round(v,3) for k,v in DEP.items()})
    for r in R:print('%-8s %8.1f late %+6.2f +- %.2f min (%d)'%r)
    import pickle;pickle.dump(R,open('times.pkl','wb'))
