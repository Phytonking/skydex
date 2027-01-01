"""Own eclipse times from raw TESS cutouts, corrected to the sun for the star's place; middle found by folding each eclipse on itself"""
import csv,glob,re,sys,numpy as np,nb
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import minimize_scalar
from clock import corr
RA,DE=209.168361,-27.255436; m,S=nb.run(nb.Q); EV=nb.eclipses(S,1595,4170,.012)
def light(s):
    h=fits.open(glob.glob(f'd/tc_t_{s}/*.fits')[0]); d=h[1].data; t=np.array(d['TIME'],float); c=np.array(d['TIMECORR'],float); F=np.array(d['FLUX'],float); k=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2)); t,c,F=t[k],c[k],F[k]; sh=corr(t-c+2457000,RA,DE)-c; x0,y0=WCS(h[2].header).all_world2pix(RA,DE,0); yy,xx=np.mgrid[:F.shape[1],:F.shape[2]]; r=np.hypot(xx-x0,yy-y0); ap=r<1.9; far=(r>3.5)&(r<5.5); bg=np.median(F[:,far],1); y=F[:,ap].sum(1)-ap.sum()*bg
    return t+sh,y/np.median(y),np.median(sh)*1440
def main():
    for s in (11,37,64,102):
        t,y,sh=light(s); print('sector',s,'%.1f to %.1f, star minus chip correction %.2f min'%(t[0],t[-1],sh)); st=np.median(np.diff(t))
        for a,pr,dist in EV:
            if not(t[0]+.1<a<t[-1]-.1): continue
            near=[e[0] for e in EV if e[0]!=a and abs(e[0]-a)<.9]; k=np.abs(t-a)<.75; ot=k&(np.abs(t-a)>.27); inn=np.abs(t-a)<.24
            for n in near: ot&=np.abs(t-n)>.27
            if ot.sum()<8 or inn.sum()<6 or (ot&(t<a)).sum()<3 or (ot&(t>a)).sum()<3: print('   ',pr,'%.3f not complete'%a); continue
            b=np.polyfit(t[ot]-a,y[ot],2); z=y/np.polyval(b,t-a)-1; sd=1.4826*np.median(np.abs(z[ot]))
            tt,zz=t[np.abs(t-a)<.3],z[np.abs(t-a)<.3]
            def f(x,tt=tt,zz=zz):
                q=np.abs(tt-a-x)<.2; u=tt[q]; o=np.argsort(u); v=np.interp(2*(a+x)-u,u[o],zz[q][o]); return ((zz[q]-v)**2).mean()
            def solve(tt,zz): g=np.arange(-.03,.0301,.002); c=[f(x,tt,zz) for x in g]; x=g[int(np.argmin(c))]; return minimize_scalar(lambda x:f(x,tt,zz),bounds=(x-.004,x+.004),method='bounded').x
            x=solve(tt,zz); rg=np.random.default_rng(1); e=np.std([solve(tt,zz+rg.normal(0,sd,len(zz))) for _ in range(20)]); dep=-np.mean(np.sort(zz)[:max(2,int(.04/st))])
            print('    %s %.5f +- %.1f min depth %.1f%% noise %.2f%% | model %.5f, late %.1f min'%(pr,a+x,e*1440,dep*100,sd*100,a,x*1440))
if __name__=='__main__': main()
