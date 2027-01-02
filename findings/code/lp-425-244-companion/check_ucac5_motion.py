# LP 425-244: weight the orbit samples by the 2001-2015 mean motion of UCAC5; control stars set the UCAC5 error
import sys,json,math,time,urllib.request,numpy as np; sys.path[:0]=['lib','wob','hvy']; import orbit as O,f as F; from b import rows; from aip_tap import aq as _aq
I='658854172256346752'; Z=next(z for z in json.load(open('orp/b.json')) if z['id']==I)
def aq(q):
    for k in range(8):
        try: return [dict(x) for x in _aq(q)]
        except Exception: time.sleep(8)
g=aq(f"select ra,dec,pmra,pmdec,parallax from gaiadr4.gaia_source where source_id={I}")[0]; print('DR4',g); 
# controls: UCAC5 stars within 40 arcmin, 12.5<G<14.5
u='http://vizier.idia.ac.za/viz-bin/asu-tsv?-source=I/340/ucac5&-c=129.02671+17.01168&-c.rs=3000&-out.all&-out.max=5000'
T=[l.split('\t') for l in urllib.request.urlopen(u,timeout=90).read().decode().splitlines() if l and l[0]!='#']; T=[t for t in (dict(zip(T[0],[x.strip() for x in r])) for r in T[3:]) if t.get('Gmag') and 12.5<float(t['Gmag'])<14.5]
ids=[r['SrcIDgaia'] for r in T]; G={}
print(len(T),T[:1]); ids=[i for i in ids if i.isdigit()]
for k in range(0,len(ids),150):
    for r in aq("select source_id,pmra,pmdec,ruwe,phot_g_mean_mag g from gaiadr4.gaia_source where source_id in (%s)"%','.join(ids[k:k+150])) or []: G[str(r['source_id'])]=r
D=np.array([[float(r['pmRA'])-float(G[r['SrcIDgaia']]['pmra']),float(r['pmDE'])-float(G[r['SrcIDgaia']]['pmdec']),float(r['e_pmRA']),float(r['e_pmDE'])] for r in T if G.get(r['SrcIDgaia'],{}).get('pmra') and G[r['SrcIDgaia']]['ruwe'] and r['pmRA'] and float(G[r['SrcIDgaia']]['ruwe'])<1.2])
mad=lambda x:1.4826*np.median(np.abs(x-np.median(x))); off=np.median(D[:,:2],0); sc=[mad(D[:,0]),mad(D[:,1])]; print('controls',len(D),'offset',off.round(2),'scatter',np.round(sc,2),'quoted',np.median(D[:,2:],0))
obs=np.array([61.2,-305.1])-off; err=np.maximum([1.9,1.7],sc); print('observed mean motion',obs.round(2),'+-',np.round(err,2))
d=O.reduce_epochs(rows(I)); s=np.hypot(d['s'],Z['fl']); A=np.load(f'orp/post_{I}.npy'); R=[]
def at(t,c,P,e,T):
    o=[]
    for psi in(math.pi/2,0):
        q=dict(t=np.array([t-2017.5]),psi=np.array([psi]),f=np.array([0.]),y=np.zeros(1)); M=np.hstack([O.base(q,1),O.orbit_cols(q,P,e,T)]); o.append(float((M@c)[0]))
    return np.array(o)
for r in A:
    P,e,T=r[1:4]; M=np.hstack([O.base(d,1),O.orbit_cols(d,P,e,T)]); w=1/s
    for _ in range(3): q=d['y']-M@O.lsq(M,d['y'],w)[0]; w=1/s/np.sqrt(1+(q/s/3)**2)
    c=O.lsq(M,d['y'],w)[0]; R.append(np.r_[(at(2015.,c,P,e,T)-at(2000.995,c,P,e,T))/14.005,c[3],c[4]])
R=np.array(R); dr=R[:,:2]-obs if abs(np.median(R[:,1])+305)<40 else R[:,:2]+[float(g['pmra']),float(g['pmdec'])]-obs
print('predicted mean motion, percentiles RA',np.percentile(dr[:,0]+obs[0],[2.5,16,50,84,97.5]).round(2),'Dec',np.percentile(dr[:,1]+obs[1],[2.5,16,50,84,97.5]).round(2),'systemic',np.median(R[:,2:],0))
W=np.exp(-.5*((dr/err)**2).sum(1)); print('effective',int(W.sum()**2/(W**2).sum()),'of',len(W),'best chi2',((dr/err)**2).sum(1).min().round(2))
def q(x,w,ps=(.025,.16,.5,.84,.975)): o=np.argsort(x); c=np.cumsum(w[o])/w.sum(); return [round(float(x[o][np.searchsorted(c,p)]),3) for p in ps]
for n,x in(('P',A[:,1]),('e',A[:,2]),('a',A[:,4]),('i',A[:,5]),('m2',A[:,8])): print(n,q(x,np.ones(len(x))),'->',q(x,W))
print('chance above 0.075 Suns: before',(A[:,8]>.075).mean().round(3),'after',(W*(A[:,8]>.075)).sum()/W.sum(),'below .0124',(W*(A[:,8]<.0124)).sum()/W.sum()); np.save('orp/lp425_w.npy',W)
