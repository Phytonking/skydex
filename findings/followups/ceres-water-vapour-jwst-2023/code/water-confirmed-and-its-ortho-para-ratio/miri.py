"""The same cold water in the 6.3 micron band, MIRI MRS channel 1 (medium, long). One number per target: strength of the whole pattern, in units of what the 2.7 micron lines predict."""
import numpy as np,warnings;from astropy.io import fits;from scipy.interpolate import BSpline;from multiprocessing import Pool;import water;from lines import NW,C
warnings.filterwarnings('ignore')
H63=water.load('d/h2o_63.txt');H26=water.load('d/h2o_26.txt');T,fo=16,2.44/3.44
ref=max(p/w for w,p,*_ in water.shine(H26,T,'001',fo) if abs(w-2.6794)<.0004);PRED=[(w,17.25*p/w/ref) for w,p,*_ in water.shine(H63,T,'010',fo)];PRED=[x for x in PRED if x[1]>.25]
OB={'Ceres':('022_t001',.330,-20.2),'empty field':('012_t008',0,-20.2),'Pallas':('023_t002',.180,None),'Hygiea':('024_t003',.108,None)}
def job(a):
    nm,b,(r1,r2)=a;o,R0,dd=OB[nm];h=fits.open(f'd/jw01244-o{o}_miri_ch1-{b}_s3d.fits');H=h['SCI'].header;c=np.array(h['SCI'].data,float);w=H['CRVAL3']+(np.arange(c.shape[0])+1-H['CRPIX3'])*H['CDELT3']
    vb=H['VELOSYS']/1e3;v0=dd-vb if dd is not None else {'Pallas':-22.6,'Hygiea':45.5}[nm]     # the two others: the NIRSpec value is used (days differ, see report)
    m=np.nanmedian(c,0);y,x=np.indices(m.shape)
    if nm=='empty field':k=np.isfinite(m)&(np.isfinite(c).mean(0)>.9);D=None
    else:
        q=np.where(m>.3*np.nanmax(m),m,0);cy,cx=(q*y).sum()/q.sum(),(q*x).sum()/q.sum();r=np.hypot(y-cy,x-cx)*.13;k=(r>R0+r1)&(r<R0+r2)&(np.isfinite(c).mean(0)>.9);D=np.nanmean(c[:,r<.3],1)
    S=np.nanmedian(c[:,k],1) if nm=='empty field' else np.nanmean(c[:,k],1);g=np.isfinite(S)&(np.isfinite(D) if D is not None else True);w,S=w[g],S[g];D=np.ones(len(w))      # the disc itself is saturated or nearly so: a plain smooth curve is used
    n=int((w[-1]-w[0])/.02);t=np.r_[[w[0]]*3,np.linspace(w[0],w[-1],n+1),[w[-1]]*3];B=BSpline.design_matrix(np.clip(w,w[0],w[-1]-1e-9),t,3).toarray();
    def one(v):
        P=np.zeros(len(w))
        for l,s in PRED:
            l=l*(1+v/C);fw=l/3500.;P+=s/NW(l)*np.exp(-.5*((w-l)/(fw/2.3548))**2)/(fw/2.3548*1e3*np.sqrt(2*np.pi))
        A=np.c_[B,P];ok=np.ones(len(w),bool)
        for _ in range(4):
            p=np.linalg.lstsq(A[ok],S[ok],rcond=None)[0];z=S-A@p;s=1.48*np.median(abs(z[ok]));ok=abs(z)<5*s
        return p[-1],s
    a,s=one(v0);o=np.array([one(v0+v)[0] for v in np.r_[np.arange(-3000,-300,45),np.arange(301,3001,45)]]);return nm,b,(r1,r2),k.sum(),np.median(S),s,a,o.std()
if __name__=='__main__':
    print('expected lines (micron, nW/m2/sr):',[(round(w,4),round(s,2)) for w,s in sorted(PRED,key=lambda x:-x[1])])
    with Pool(8) as p:
        for r in p.imap(job,[(n,b,q) for n in OB for b in('medium','long') for q in(((0,9),) if n=='empty field' else ((.5,1.2),(1.2,2.5)))]):print('%-12s %-6s ring %s pixels %d level %.0f noise %.1f MJy/sr: strength %.1f +- %.1f of the prediction'%r)
