"""Blind search for the period of the pair in the spectra alone (phase free, swing 82, pair against C by 20.5 km/s); chart data."""
import ctrl
from ctrl import *
def g1(a):
    per,n=a;o=[pg(G0-20.5*S3.W-82*np.sin(2*np.pi*((t-T0)/per-x)),G0-20.5*S3.W+82*np.sin(2*np.pi*((t-T0)/per-x))) for x in np.arange(0,.5,1/n)];return max(o)
KK=np.arange(0,161,5.);SN=np.sin(2*np.pi*(t-T0)/P)
def prof(seed):
    if seed:ctrl.simset(-seed,True)
    else:S3.data([x[3] for x in D])
    return [pg(G0-20.5*S3.W-k*SN,G0-20.5*S3.W+k*SN) for k in KK]
if __name__=='__main__':
    setup();S3.data([x[3] for x in D]);B=t.max()-t.min()
    fr=np.arange(1/8,1/1.2,.25/B)
    with Pool(5) as p:
        z=np.array(p.map(g1,[(1/f,32) for f in fr],50));i=np.argsort(z)[::-1];u=[]
        for j in i:
            if all(abs(fr[j]-fr[k])>3/B for k in u):u.append(j)
            if len(u)>=8:break
        print('periods tried',len(fr),'1.2 to 8 d; best separate ones:',' '.join('%.5f d:%.0f'%(1/fr[j],z[j]) for j in u));print('beat of frequencies with the true one [1/d]:',' '.join('%+.3f'%(fr[j]-1/P) for j in u))
        f2=np.arange(1/P-.002,1/P+.002,.03/B);y=np.array(p.map(g1,[(1/f,40) for f in f2],5));print('fine search: best period %.5f d (dips: %.5f), gain %.0f'%(1/f2[y.argmax()],P,y.max()))
        R=np.array(p.map(prof,range(0,31),1))
    for f,q in(('c_real.csv',R[0]),('c_none.csv',R[1:].max(0))):open(f,'w').write('k,g\n'+''.join('%d,%.1f\n'%v for v in zip(KK,q)));print(f,' '.join('%d:%.0f'%v for v in zip(KK,q)))
