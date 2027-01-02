"""Gaia single passes of the faint star and its brighter neighbour against the eclipse clock of TESS."""
import csv,numpy as np
from fitt import shape,T0
q=np.load('fit.npy');P=q[0];csv.field_size_limit(10**8)
N={'5245835160846589440':'TIC 845715917','5245835160855110016':'neighbour'}
def load(s):
    R=[r for r in csv.DictReader(open(f'd/{s}.EPOCH_PHOTOMETRY')) if r['g_flux']];return np.array([(float(r['g_obs_time'])-1802.5,float(r['g_flux']),float(r['g_flux_error']),float(r['g_n_obs'])) for r in R])
X={s:load(s) for s in N}
def main(t):x=t-T0-q[1];x=x-P*np.round(x/P);return shape(x,q[3],q[4],0)
def sec(t):x=t-T0-q[1]-q[2];x=x-P*np.round(x/P);return shape(x,q[5],q[4],0)
def ph(t):return ((t-T0-q[1])/P+.25)%1-.25
if __name__=='__main__':
    a,b=X.values();fa=np.median(a[:,1]);
    print('passes',len(a),len(b));s0=1.48*np.median(abs(a[:,1]/fa-1));print('usual scatter of the faint star %.2f%%'%(100*s0))
    for t,f,e,n in a:
        if main(t)>.03 or sec(t)>.03:
            j=np.argmin(abs(b[:,0]-t));print('BTJD %.3f phase %+.4f expected share of main %.2f, second %.2f | light %.3f +- %.3f (%d detectors) | neighbour %s'%(t,ph(t),main(t),sec(t),f/fa,e/fa,n,'%.3f +- %.3f'%(b[j,1]/np.median(b[:,1]),b[j,2]/np.median(b[:,1])) if abs(b[j,0]-t)<.01 else '-'))
    o=np.argsort(a[:,1]);print('the faintest eight:',' '.join('%.3f@%.3f(%d)'%(a[i,1]/fa,ph(a[i,0]),a[i,3]) for i in o[:8]))
    # fit depth; compare with wrong clocks
    sig=np.hypot(a[:,2]/fa,.008)
    def gain(sh,P2=None):
        x=a[:,0]+sh;A=np.c_[main(x),sec(x)];y=1-a[:,1]/fa;w=1/sig;h=(A.sum(0)>.05)
        if not h.any():return 0,np.zeros(2)
        p=np.zeros(2);p[h]=np.linalg.lstsq(A[:,h]*w[:,None],y*w,rcond=None)[0];p=np.clip(p,0,None);r=lambda u:(np.clip((y-u)*w,-6,6)**2).sum();return r(0*y)-r(A@p),p
    g,p=gain(0);c=[gain(u)[0] for u in np.arange(.1,P-.1,.01)];print('gain at the TESS clock %.1f, depth main %.3f second %.3f; wrong clocks: best %.1f, as good %d of %d'%(g,*p,max(c),sum(np.array(c)>=g),len(c)))
    for s,n in N.items():
        for r in csv.DictReader(open(f'd/{s}.CCD')):
            T=np.array([float(v) if v.strip() not in('NaN','null','') else np.nan for v in r['af_obs_time'].strip('()').split(',')]);F=np.array([float(v) if v.strip() not in('NaN','null','') else np.nan for v in r['af_flux'].strip('()').split(',')]);t=np.nanmedian(T)-1802.5
            if min(abs(t-1100.44),abs(t-1100.51),abs(t-1670.49))<.01:print(n,'%.3f'%t,'nine detectors:',(F/np.median(X[s][:,1])).round(3),'finder',r['sm_flux'] and round(float(r['sm_flux'])/np.median(X[s][:,1]),3))
