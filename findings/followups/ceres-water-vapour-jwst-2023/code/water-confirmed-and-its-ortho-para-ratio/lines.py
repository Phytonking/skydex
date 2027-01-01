"""Fit of the water lines in the ring spectra: disc light times a smooth curve, a small shift and blur of the disc light, plus narrow lines. Errors from the same fit with the whole line set moved elsewhere."""
import sys,numpy as np;from scipy.interpolate import BSpline
WET=[2.63062,2.64587,2.67940,2.69593,2.71118]; DRY=[2.6267,2.6671,2.6938,2.7203]
V={'001':-47.,'005':-22.6,'006':45.5};C=299792.458
def basis(w,D,dk=.02):
    n=int(round((w[-1]-w[0])/dk));t=np.r_[[w[0]]*3,np.linspace(w[0],w[-1],n+1),[w[-1]]*3];B=BSpline.design_matrix(np.clip(w,w[0],w[-1]-1e-9),t,3).toarray();d1=np.gradient(D);d2=np.gradient(d1)
    return np.c_[B*D[:,None],d1,d2]
def gauss(w,l,fw):s=fw/2.3548;return np.exp(-.5*((w-l)/s)**2)/(s*1e3*np.sqrt(2*np.pi))     # unit area per nm
NW=lambda l:1e-20*2.998e8*1e-9/(l*1e-6)**2*1e9                                             # MJy/sr nm -> nW/m2/sr
def fit(w,D,S,L,fw=.00088,dk=.02,clip=4,win=(2.585,2.755)):
    k=(w>win[0])&(w<win[1]);w,D,S=w[k],D[k],S[k];A=np.c_[basis(w,D/np.median(D),dk),np.array([gauss(w,l,fw)for l in L]).T];near=np.min(abs(w[:,None]-np.array(L)),1)<fw;ok=np.ones(len(w),bool)
    for _ in range(5):
        p=np.linalg.lstsq(A[ok],S[ok],rcond=None)[0];z=S-A@p;s=1.48*np.median(abs(z[ok]));ok=(abs(z)<clip*s)|near
    return p[-len(L):]*np.array([NW(l)for l in L]),s,(w,S-A[:,:-len(L)]@p[:-len(L)])
def moved(w,D,S,L,v0,**kw):
    """the same fit with the whole set moved by 300-2500 km/s, no line within 250 km/s of a real one"""
    real=np.array(WET+DRY)*(1+v0/C);o=[]
    for v in np.r_[np.arange(-2500,-299,55),np.arange(300,2501,55)]:
        l=np.array(L)*(1+(v0+v)/C);far=np.min(abs(l[:,None]/real-1),1)*C>250
        a=fit(w,D,S,list(l),**kw)[0];o.append(np.where(far&(l>2.59)&(l<2.75),a,np.nan))
    return np.array(o)
def load(o,n):z=np.load(f'd/ring_{o}_{n}.npz');return z['w'],z['D'],z['S']
if __name__=='__main__':
    import os
    nm={'001':'Ceres','005':'Pallas','006':'Hygiea'}
    for o in('001','005','006'):
        N=[n for n in(1,2,3) if os.path.exists(f'd/ring_{o}_{n}.npz')]
        if not N:continue
        L=[l*(1+V[o]/C) for l in WET+DRY]
        for r in range(4):
            w,D,S=load(o,N[0]);M=[load(o,n)[2][r]/1 for n in N];DD=[load(o,n)[1] for n in N]
            a=np.array([fit(w,d,s,L)[0] for d,s in zip(DD,M)]);b=np.array([moved(w,d,s,WET+DRY,V[o]) for d,s in zip(DD,M)])
            e=np.nanstd(b.mean(0),0);print(nm[o],'ring',r,' '.join('%5.1f+-%.1f'%x for x in zip(a.mean(0),e)),' by pointing 2.679:',np.round(a[:,2],1))
