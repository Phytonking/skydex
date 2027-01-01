"""Star images: M = from Makemake, all visits; Mv = per Makemake visit (for focus changes); G = from Gonggong, leaving one visit out. usage: psf.py"""
from lib import *
import pickle
from multiprocessing import Pool
g,gt,m=pickle.load(open('d/frames.pkl','rb'))
MF={fl:np.median([f['F'] for f in m if f['filt']==fl]) for fl in ('F350LP','F606W','F814W')}
m=[f for f in m if abs(f['F']/MF[f['filt']]-1)<.04]   # drops frames where a cosmic ray was taken for the target
def iterate(fr,C=None,n=5,reg=3e-2):
    for f in fr: f['good']=np.ones_like(f['ok']);f['m']=f['F']*0+0*f['d']
    for f in fr: f['m']=np.maximum(f['d']-f['b'],0); f['F']=f['m'][np.hypot(f['X']-f['c'][0],f['Y']-f['c'][1])<14].sum()
    if C is None: C=build(fr,reg=reg)            # start: stacked on the centroids
    for it in range(n):
        for f in fr: centre(C,f,clip=[30,10,6,5,5][min(it,4)],tol=[.5,.2,.1,.05,.03][min(it,4)])
        C=build(fr,reg=reg)
        y,x=np.mgrid[-K:K+1,-K:K+1]*H; core=np.hypot(x,y)<4
        w=C*core; C0=(w*x).sum()/w.sum(),(w*y).sum()/w.sum()   # keep the centroid of the star image at zero
        for f in fr: f['c']=f['c']+np.array(C0)
        C=build(fr,reg=reg); s=C[np.hypot(x,y)<14].sum()*H*H; C/=s
        for f in fr: f['F']*=s
    return C,[(f['name'],f['chi'],f['F'],f['b'],*f['c'],int((~f['good']).sum())) for f in fr]
def job(k):
    fl,v=k; fr=[f for f in m if f['filt']==fl and (v is None or f['visit']==v)]; return iterate(fr)
if __name__=='__main__':
    jobs=[(fl,None) for fl in ('F350LP','F606W','F814W')]
    with Pool(3) as p: r=p.map(job,jobs)
    for j,(C,t) in zip(jobs,r):
        c=np.array([x[1] for x in t]); print(j,'frames',len(t),'chi median %.2f max %.2f'%(np.median(c),c.max()),'peak %.3f'%C.max(),'F %.0f'%np.median([x[2] for x in t]),'masked',np.median([x[-1] for x in t])); 
        for v in sorted({x[0][:6] for x in t}): print('   ',v,'chi %.2f'%np.median([x[1] for x in t if x[0][:6]==v]))
    pickle.dump({j[0]:x[0] for j,x in zip(jobs,r)},open('d/psfM.pkl','wb'))
