import json,math,sys,numpy as np; sys.path[:0]=['lib','wob']; import b as W; from concurrent.futures import ProcessPoolExecutor as X
TT=np.array([(3.0,1.3),(4.0,1.10),(4.6,1.0),(5.5,.88),(6.3,.78),(7.0,.70),(7.6,.64),(8.2,.58),(8.9,.50),(9.5,.43),(10.1,.36),(10.8,.28),(11.6,.20),(12.3,.16),(13.3,.12),(14.5,.10),(16,.08)])
def go(o):
    try: return W.one(o)
    except Exception as e: return dict(o,n=0,err=str(e)[:80])
if __name__=='__main__':
    S=json.load(open('orp/a.json')); J=[]
    for s in S:
        if s['tabs']: continue
        p=float(s['parallax']); M=float(s['phot_g_mean_mag'])+5*math.log10(p)-10; J.append(dict(id=str(s['source_id']),p=p,G=float(s['phot_g_mean_mag']),M=M,m=float(np.interp(M,TT[:,0],TT[:,1])),col=s['bp_rp'],ruwe=float(s['ruwe']),mp=s['ipd_frac_multi_peak'],ra=s['ra'],dec=s['dec'],k='',sep=0))
    with X() as x: Z=list(x.map(go,J))
    json.dump(Z,open('orp/b.json','w')); print('stars',len(Z),'with data',sum(z['n']>0 for z in Z),'F>30',sum(z['n']>24 and z['Fz']>30 and z['P']<1.5*z['span'] for z in Z))
