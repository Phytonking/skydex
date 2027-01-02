"""Control for the positions: 24 ordinary stars of the same brightness near NSVS 1908490, same scans by Gaia. How often does a circular orbit near 180 days improve the fit as much?"""
import csv,os,sys,requests,numpy as np
from multiprocessing.pool import ThreadPool
from tap import tap
from ap import load,base,fit
def get(i):
    f=f'd/ac/EPOCH_ASTROMETRY_{i}.csv'
    if not os.path.exists(f):
        v=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(ID='Gaia DR4 '+i,FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_ASTROMETRY'),timeout=90).text;open(f,'w').write(v)
    return i
def scan(i,d):
    D=load(i,d);X=base(D);p,C,r,n=fit(X,D[:,3],D[:,4]);t=(D[:,0]+7.5)*365.25-1802.5;W=1/np.hypot(D[:,4],n);ok=abs(r*W)<5;W=W*ok;s,c=np.sin(D[:,1]),np.cos(D[:,1]);c0=((r*W)**2).sum();G=1/np.arange(1/1500,1/20,1/20000.);Z=[]
    for P2 in G:a=2*np.pi*t/P2;A=np.c_[X,s*np.cos(a),s*np.sin(a),c*np.cos(a),c*np.sin(a)]*W[:,None];z=np.linalg.lstsq(A,D[:,3]*W,rcond=None)[0];Z.append(c0-((D[:,3]*W-A@z)**2).sum())
    Z=np.array(Z);k=(G>174)&(G<187);a=2*np.pi*t/181;A=np.c_[X,s*np.cos(a),s*np.sin(a),c*np.cos(a),c*np.sin(a)]*W[:,None];z=np.linalg.lstsq(A,D[:,3]*W,rcond=None)[0];return len(D),n,np.linalg.svd(z[5:].reshape(2,2))[1][0],Z[k].max(),Z.max(),G[Z.argmax()],Z[G>60].max(),G[G>60][Z[G>60].argmax()]
if __name__=='__main__':
    os.makedirs('d/ac',exist_ok=True)
    tap("SELECT TOP 24 source_id,ra,dec,phot_g_mean_mag,bp_rp,ruwe,DISTANCE(POINT(ra,dec),POINT(34.439296,58.994531)) AS dist FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(34.439296,58.994531,1.5)) AND phot_g_mean_mag BETWEEN 10.9 AND 11.6 AND ruwe<1.15 ORDER BY dist",'actl.csv')
    I=[r['source_id'] for r in csv.DictReader(open('actl.csv')) if r['source_id']!='459181417551676672']
    with ThreadPool(6) as p:
        for i in p.imap(get,I):
            try:print(i,'passes %d, extra scatter %.3f mas, half axis at 181 d %.3f mas, gain near 180 d %.1f, best anywhere %.1f at %.1f d, best above 60 d %.1f at %.1f d'%scan(i,'d/ac'),flush=True)
            except Exception as e:print(i,'failed',str(e)[:60])
    print('NSVS 1908490','passes %d, extra scatter %.3f mas, half axis at 181 d %.3f mas, gain near 180 d %.1f, best anywhere %.1f at %.1f d, best above 60 d %.1f at %.1f d'%scan('X','d/nsvs'))
