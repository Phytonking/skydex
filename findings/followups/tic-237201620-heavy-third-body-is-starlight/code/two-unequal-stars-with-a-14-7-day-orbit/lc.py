"""TESS light curve of TIC 237201620 (QLP, all sectors): fold on the 10.6-h eclipse clock, subtract, look for eclipses at 14.66 d and other periods."""
import glob,numpy as np
from astropy.io import fits
from quad import phase
T=[];F=[];S=[]
for f in sorted(glob.glob('d/lc/*237201620*')):
    h=fits.open(f);d=h[1].data;n=d.names;c='KSPSAP_FLUX' if 'KSPSAP_FLUX' in n else 'DET_FLUX';r='SAP_FLUX';q=(d['QUALITY']&4095)==0
    y=np.array(d[r],float);t=np.array(d['TIME'],float);ok=q&np.isfinite(y)&np.isfinite(t);t,y=t[ok],y[ok];y/=np.median(y);T.append(t);F.append(y);S.append(0*t+h[0].header['SECTOR'])
T,F,S=map(np.concatenate,(T,F,S));o=np.argsort(T);T,F,S=T[o],F[o],S[o];np.save('lc.npy',[T,F,S])
p=phase(T);b=np.arange(0,1,.02);print(len(T),len(set(S)),'fold',[round(float(np.median(F[(p>=x)&(p<x+.02)])),4) for x in b])
