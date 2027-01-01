"""TIC 199632809: shape of the orbit from parts of Gaia's positions; TIC 259168350: ratio of the masses."""
import sys,numpy as np,wide2 as w
from multiprocessing import Pool
JA=.056;al=np.arange(w.NA);o=np.argsort(w.d['t'])
S={'all':al,'odd':al[::2],'even':al[1::2],'without first quarter':o[w.NA//4:],'without last quarter':o[:-w.NA//4]}
def f(a):
    n,e=a;B=None
    for s in(1,-1):
        for T in(-1.5,-.5,.5,1.5):
            for O in(0,1.5,3,4.5):
                g=lambda z:np.r_[z[0],e if e else z[1],z[2:]]
                r=w.least_squares(lambda z:np.concatenate(w.model(g(z),JA,1,S[n],al[:w.NV],'a')),[np.log(3.51),.4,T,3,O,s*.8,4.4,6,.707],x_scale=w.XS,bounds=(w.LO,w.HI),max_nfev=80)
                if B is None or r.cost<B[0]:B=(r.cost,g(r.x))
    return n,e,2*B[0],B[1]
if __name__=='__main__':
    with Pool(9) as p:
        for n,e,c,x in p.map(f,[(n,e) for n in S for e in(None,.33)],chunksize=1):print(n,len(S[n]),'e',e or 'free','-> %.3f'%x[1],'P %.0f tilt %.1f a %.2f chi2 %.1f'%(np.exp(x[0])*365.25,np.degrees(np.arccos(abs(x[5]))),x[6],c))
    B=np.load('wide.npy');q=B[:,1]/B[:,0];print('259168350 pair/third',np.round(np.percentile(q,[2.5,16,50,84,97.5]),3))
