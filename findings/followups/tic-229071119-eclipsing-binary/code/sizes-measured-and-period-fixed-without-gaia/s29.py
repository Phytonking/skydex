"""The eclipse in sector 29: the finding could not use it (flagged frames). Which flags, and does the clock hold?"""
import numpy as np,glob
from astropy.io import fits
from scipy.optimize import least_squares
from times import shape,T0,P
from sunclock import corr
h=fits.open(glob.glob('d/t/tic/29/*.fits')[0])[1].data;t=np.array(h['TIME'],float);tc=np.array(h['TIMECORR'],float);F=np.array(h['FLUX'],float);t=t-tc+corr(t-tc+2457000,354.33244,-31.95096);Q=np.array(h['QUALITY']);I=np.nanmedian(F,0);yy,xx=np.mgrid[:9,:9]
m=np.hypot(xx-4,yy-4)<2.2;b=np.nanmedian(F[:,I<np.nanpercentile(I,25)],1);f=F[:,m].sum(1)-b*m.sum();x=t-T0-34*P
k=abs(x)<.6;print('frames within 0.6 d',k.sum(),'flags',dict(zip(*np.unique(Q[k],return_counts=True))));print('sky near the eclipse, lowest and highest',np.nanmin(b[k]),np.nanmax(b[k]),'usual',np.nanmedian(b));
k&=np.isfinite(f)&(F.sum((1,2))>0);print('offsets with light (d): %.3f to %.3f'%(x[k].min(),x[k].max()))
Y=f[k]/np.nanmedian(f);X=x[k]
for a,c in zip(X,Y):print('%.3f:%.4f'%(a,c),end=' ')
g=abs(X)<.09
r=least_squares(lambda p:(Y[g]-p[2]*(1-p[1]*shape(X[g]-p[0],.0491,2.58,600)))/.001,[0,.148,1],x_scale=[.001,.01,.01]);C=np.linalg.inv(r.jac.T@r.jac)*2*r.cost/(g.sum()-3);print('\nmiddle %+.2f +- %.2f min off the clock, depth %.4f +- %.4f from %d frames'%(r.x[0]*1440,C[0,0]**.5*1440,r.x[1],C[1,1]**.5,g.sum()))
