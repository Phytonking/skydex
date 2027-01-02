"""Controls: (1) Gaia passes along the same scan direction but outside eclipse; (2) the same clock test on the neighbour; (3) where wrong clocks fit."""
import csv,numpy as np
import gaia
from gaia import X,ph,main,sec,P
csv.field_size_limit(10**8)
e,n='5245835160846589440','5245835160855110016'
def angles(s):
    o=[]
    for r in csv.DictReader(open(f'd/{s}.EPOCH_ASTROMETRY')):
        g=lambda k:np.nanmedian([float(v) if v.strip() not in('NaN','null','') else np.nan for v in r[k].strip('()').split(',')]);o.append((g('obs_time_tcb')/1e9/86400-1802.5,g('scan_pos_angle')))
    return np.array(o)
A=angles(e);x=X[e];f=np.median(x[:,1])
flags={round(float(r['g_obs_time'])-1802.5,2):r['phot_ccd_proc_flags'] for r in csv.DictReader(open(f'd/{e}.EPOCH_PHOTOMETRY')) if r['g_flux']}
for t0 in(1100.437,1670.486,602.434):
    a0=A[np.argmin(abs(A[:,0]-t0)),1];print('pass %.3f, scan direction %.1f, flags %s'%(t0,a0,flags.get(round(t0,2))))
    q=[]
    for t,a in A:
        j=np.argmin(abs(x[:,0]-t));d=abs((a-a0+180)%360-180)
        if d<12 and abs(x[j,0]-t)<.01 and main(t)<.03 and sec(t)<.03:q.append((x[j,1]/f,t,a))
    print('   same direction within 12 degrees, outside eclipse:',' '.join('%.3f'%v[0] for v in q))
fl=list(flags.values());k=[v for t,v in flags.items() if abs(t-1100.44)<.02];print('flags as in the deep pass are seen in',sum(v==k[0] for v in fl),'of',len(fl),'passes')
# the readings of the star outside eclipse
o=(main(x[:,0])<.03)&(sec(x[:,0])<.03);v=x[o,1]/f;print('outside eclipse',o.sum(),'passes, lowest',np.sort(v)[:4].round(3),'highest',np.sort(v)[-3:].round(3))
def test(s,ok,lab):
    x=X[s][ok];f=np.median(x[:,1]);y=1-x[:,1]/f;w=1/np.hypot(x[:,2]/f,.008)
    def gain(u):
        M=np.c_[main(x[:,0]+u),sec(x[:,0]+u)];h=M.sum(0)>.05;p=np.zeros(2)
        if h.any():p[h]=np.linalg.lstsq(M[:,h]*w[:,None],y*w,rcond=None)[0].clip(0)
        r=lambda z:(np.clip((y-z)*w,-6,6)**2).sum();return r(0*y)-r(M@p),p
    g,p=gain(0);U=np.arange(.1,P-.1,.005);G=[gain(u) for u in U];print(lab,len(x),'passes: gain %.1f, main %.3f, second %.3f'%(g,*p),'| wrong clocks that do as well:',[(round(u,3),round(z[0],1),z[1].round(3).tolist()) for u,z in zip(U,G) if z[0]>=g-1][:4],'| best away from half a turn %.1f'%max(z[0] for u,z in zip(U,G) if abs(u-P/2)>.1))
test(e,np.ones(len(x),bool),'TIC 845715917');b=X[n];c=b[:,1]/np.median(b[:,1]);test(n,c<1.1,'neighbour, passes without blending')
# light lost against the three stars
for nm,G,C in(('TIC 845715917',15.318,.907),('neighbour',14.578,.861),('close companion of the neighbour',14.891,.87)):
    T=G-.00522555*C**3+.0891337*C**2-.633923*C+.0324473;F=10**(.4*(20.44-T));print(nm,'TESS magnitude %.2f, %.0f e/s; 36 e/s in an aperture holding 70/80/90%% of the light = loss of'%(T,F),[round(36/h/F,2) for h in(.7,.8,.9)])
