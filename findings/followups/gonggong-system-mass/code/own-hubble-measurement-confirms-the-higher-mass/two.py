"""Moon place per visit with two star images. M: Makemake + focus patterns. G: Gonggong itself in the other visits (moon taken off)."""
from moon import *
import sys,csv
from multiprocessing import Pool
D=dict(idmg10='2017-10-03',idmg11='2017-10-11',idmg12='2017-10-18',idmg13='2017-12-05',idx704='2019-07-24',idx705='2019-07-30',idx706='2019-08-12')
g,gt,m=pickle.load(open('d/frames.pkl','rb')); P=pickle.load(open('d/psfM.pkl','rb')); BS=pickle.load(open('d/basis.pkl','rb'))
def rescue(L,kind):
    """idmg11ppq: a cosmic ray 9 pixels away was taken for Gonggong; start from the place in the twin frame idmg11prq instead"""
    t=[f for f in L if f['name']=='idmg11prq'][0]
    for k,f in enumerate(L):
        if f['name']=='idmg11ppq': n=load(f'd/{kind}/idmg11ppq_{kind}.fits',tuple(np.round(t['c']).astype(int))); n['c']=t['c'].copy(); n['F']=t['F']; L[k]=n
    return L
g=rescue(g,'flc'); gt=rescue(gt,'flt')
pub={(r['date'],r['filters']):(float(r['east_mas']),float(r['north_mas'])) for r in csv.DictReader(open('entry/positions.csv'))}
def start(a):
    v,C,src=a; fr=[f for f in src if f['visit']==v]; s=Visit(fr,C,BS).fit(); mp=s.search(); k=mp[:,3].argmax(); o=np.hypot(mp[:,0]-mp[k,0],mp[:,1]-mp[k,1])>120; k2=np.where(o)[0][mp[o,3].argmax()]
    s2=Visit(fr,C,BS).fit(); s2.fit(mp[k,:2],n=8); return v,s2,mp[k],mp[k2],s.chi2/s.n
def others(a):
    """star image for visit v from all other visits; the fitted moon is taken off first"""
    v,S=a; C={}
    for fl in S[v].fl:
        if fl=='F814W': C[fl]=P[fl]; continue    # only four other frames exist: too few, so Makemake is kept here
        fr=[];sub=[]
        for u in S:
            if u==v or fl not in S[u].fl: continue
            s=S[u]
            for f in s.fr:
                if f['filt']!=fl or f['F']<5000: continue
                f['m']=f['F']*s.host(f); fr.append(f)
                # also take off the fitted visit-to-visit change, so every frame is on the same footing
                sub.append(f['F']*s.q[fl]*s.sat(f)+f['pl'][0]*(f['X']-f['c'][0])+f['pl'][1]*(f['Y']-f['c'][1])+f['m'])
        C[fl]=P[fl]+build(fr,sub=sub,reg=1. if fl=='F350LP' else 3.); 
    return v,C
def show(tag,r,src='all'):
    v,s,b1,b2,c0=r; e=np.sqrt(np.diag(s.V)); p=pub[D[v],'all']
    print(tag,D[v],'blind %5d %5d z %.1f | next %5d %5d z %.1f | fit %.1f %.1f +- %.1f %.1f'%(b1[0],b1[1],b1[3],b2[0],b2[1],b2[3],*s.d,*e[:2]),'ratio',{k:'%.4f'%x for k,x in s.q.items()},'chi2/n %.3f->%.3f'%(c0,s.chi2/s.n),'minus entry %.1f %.1f'%(s.d[0]-p[0],s.d[1]-p[1]),'light',round(min(f['F'] for f in s.fr)))
if __name__=='__main__':
    with Pool(7) as p:
        r=p.map(start,[(v,P,g) for v in D]); [show('M',x) for x in r]; S={x[0]:x[1] for x in r}
        for it in range(2):
            C=dict(p.map(others,[(v,S) for v in D])); r2=p.map(start,[(v,C[v],g) for v in D]); S={x[0]:x[1] for x in r2}
        [show('G',x) for x in r2]
    pickle.dump(dict(M={x[0]:x[1] for x in r},G=S,CG=C),open('d/two.pkl','wb'))
