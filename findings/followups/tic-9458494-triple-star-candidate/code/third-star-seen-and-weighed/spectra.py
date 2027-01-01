"""Reading Gaia DR4 single spectra and template stars."""
import csv,glob,sys,numpy as np
C=299792.458
def kep(t,P,e,w,Tp):
    M=2*np.pi*(((t-Tp)/P+.5)%1-.5);E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(n+w)+e*np.cos(w)
def broad(s,b):
    st=3.;n=max(int(b/st)+1,1)
    if b<4:return s
    v=np.arange(-n,n+1)*st;x=np.clip(1-(v/b)**2,0,1);k=2*.4*np.sqrt(x)+.3*np.pi*x;k/=k.sum();return np.convolve(np.pad(s,n,mode='edge'),k,'valid')
def tpl(n,b):
    w,s=np.load(f'tpl_{n}.npy');g=np.isfinite(s);return np.log(w[g]),broad(s[g],b)-1
def load(n):
    V={r['transit_id']:float(r['obs_time_rv'])-1802.5 for r in csv.DictReader(open(f'd/{n}_EPOCH_PARAMETERS_RVS_SINGLE'))};o=[]
    for f in glob.glob(f'd/{n}/*.csv'):
        R=[r for r in csv.DictReader(open(f)) if r['flux'] and r['flux_error']];k=R[0]['transit_id'];w,y,e=[np.array([float(r[c]) for r in R]) for c in('wavelength','flux','flux_error')];w=w*10
        m=(w>8484)&(w<8686)&np.isfinite(y)&(e>0);lw=np.log(w[m]);u=(lw-lw.mean())/np.ptp(lw);Q=np.linalg.qr(np.c_[1+0*u,u,u*u]/e[m,None])[0];q=y[m]/e[m];o.append((V[k],(lw,1/e[m],Q,q-Q@(Q.T@q))))
    return sorted(o,key=lambda x:x[0])
