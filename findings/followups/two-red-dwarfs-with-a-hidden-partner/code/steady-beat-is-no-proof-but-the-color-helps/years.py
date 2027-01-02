"""Both parts of the light wave year by year: wave twice per orbit (egg shape) and wave once per orbit (spots, or a dark or lit side)."""
import numpy as np
from light import S,load,period,b
def fit(t,f,e,P,T):
    x=2*np.pi*(t-T)/P;A=np.c_[np.ones(len(t)),np.cos(x),np.sin(x),np.cos(2*x),np.sin(2*x)];w=1/np.hypot(e,.01);g=np.ones(len(t),bool)
    for _ in range(3):
        p=np.linalg.lstsq(A[g]*w[g,None],f[g]*w[g],rcond=None)[0];r=(f-A@p)*w;g=abs(r)<4*max(1,1.48*np.median(abs(r)))
    c=max(1,(r[g]**2).mean());C=np.linalg.inv((A[g]*w[g,None]).T@(A[g]*w[g,None]))*c;return p,C,g.sum()
if __name__=='__main__':
    for n,nm,ra,de,mjd,ex,cyc in S:
        D=load(n,ra,de);P,_,_=period(D,2*cyc/1440);T=b(mjd+ex/172800,ra,de);print(nm,'P %.7f'%P)
        for lab,ks in(('Gaia G',('Gaia G',)),('ZTF r+i',('ZTF r','ZTF i'))):
            t=np.concatenate([D[k][0] for k in ks if k in D]);f=np.concatenate([D[k][1] for k in ks if k in D]);e=np.concatenate([D[k][2] for k in ks if k in D]);o=[]
            for a,z in((-200,500),(500,1100),(1100,1860)) if lab=='Gaia G' else ((1150,1750),(1750,2150),(2150,2500),(2500,2900),(2900,3400),(3400,4100)):
                m=(t>a)&(t<z)
                if m.sum()<20:continue
                p,C,k=fit(t[m],f[m],e[m],P,T);A1,A2=np.hypot(*p[1:3]),np.hypot(*p[3:5]);o.append('%d-%d(%d): once %.1f+-%.1f%% at %.2f, twice %.1f+-%.1f%% at %.3f+-%.3f'%(a,z,k,100*A1,100*C[1,1]**.5,np.arctan2(p[2],p[1])/2/np.pi%1,100*A2,100*C[3,3]**.5,(np.arctan2(p[4],p[3])/4/np.pi)%.5,C[3,3]**.5/A2/4/np.pi))
            print('  ',lab,'\n      '+'\n      '.join(o))
