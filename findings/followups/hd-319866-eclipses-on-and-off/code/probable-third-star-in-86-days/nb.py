"""Neighbours: same Kepler orbit as HD 319866 (85.84 d, e 0.6, same closest approach) fitted to the Gaia positions of ordinary stars nearby, sizes free; and the same at 76.55, 97.5, 112.9 d."""
import glob,numpy as np
from ap import load,base,fit
from kep import nu
def gain(D,P2,e,Tp):
    X=base(D);p,C,r,n=fit(X,D[:,3],D[:,4]);tp=(D[:,0]+7.5)*365.25-1802.5;W=1/np.hypot(D[:,4],n);ok=abs(r*W)<5;W=W*ok;s,c=np.sin(D[:,1]),np.cos(D[:,1]);E,v,M=nu(2*np.pi*(tp-Tp)/P2,e);a=np.cos(E)-e;b=np.sqrt(1-e*e)*np.sin(E);A=np.c_[X,s*a,s*b,c*a,c*b]*W[:,None];z=np.linalg.lstsq(A,D[:,3]*W,rcond=None)[0];return ((r*W)**2).sum()-((D[:,3]*W-A@z)**2).sum(),np.linalg.svd(z[5:].reshape(2,2))[1][0],n,len(D)
O=[(85.84,.6,3793.6),(76.54,.6,3790.6),(97.54,.6,3793.2),(111.85,.6,3794.4)]
H=[gain(load('X','d/nsvs'),*o) for o in O];print('HD 319866 gains',' '.join('%.1f d: %.1f (half axis %.3f mas)'%(o[0],h[0],h[1]) for o,h in zip(O,H)))
R=[]
for f in sorted(glob.glob('d/ac/EPOCH*.csv')):
    i=f.split('_')[-1][:-4]
    try:D=load(i,'d/ac')
    except Exception:continue
    if len(D)<40:continue
    R.append([gain(D,*o)[0] for o in O]+[gain(D,*O[0])[2]])
R=np.array(R);print('neighbours',len(R),'| gain at 85.84 d: median %.1f, highest three'%np.median(R[:,0]),np.round(np.sort(R[:,0])[-3:],1),'| as large as HD 319866: %d; at any of the four periods: %d'%((R[:,0]>=H[0][0]).sum(),(R[:,:4].max(1)>=H[0][0]).sum()))
