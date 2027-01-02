"""ZTF star lists of single pictures around November 2025: star two against steady neighbours in the same picture."""
import csv,subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
RA,DE=313.796619,44.837336
def path(r):
    f=r['filefracday'];return f"https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r['field']):06d}_{r['filtercode']}_c{int(r['ccdid']):02d}_{r['imgtypecode']}_q{r['qid']}_psfcat.fits",f"d/cat/{f}_{r['filtercode']}.fits"
if __name__=='__main__':
    R=[r for r in csv.DictReader(open('d/b.img')) if 60976<float(r['obsjd'])-2400000.5<61012]
    def get(r):
        u,o=path(r)
        import os
        import time
        for _ in range(6):  # the archive answers 503 when asked too fast
            if os.path.exists(o) and os.path.getsize(o)>5000:break
            subprocess.run(['curl','-sL','-m','80',u,'-o',o]);time.sleep(1.5)
    with ThreadPoolExecutor(2) as p:list(p.map(get,R))
    S=[]
    for r in R:
        try:d=fits.open(path(r)[1])[1].data
        except Exception as e:print('no file',path(r)[1],str(e)[:50]);continue
        k=(abs(d['dec']-DE)<.12)&(abs(d['ra']-RA)<.17)&(d['flags']==0);S.append((r,d['ra'][k],d['dec'][k],d['mag'][k],d['sigmag'][k]))
    for b in('zg','zr'):
        q=[s for s in S if s[0]['filtercode']==b]
        if not q:continue
        ref=max(q,key=lambda s:len(s[1]));i=np.argsort(ref[3]);i=i[(ref[4][i]<.03)][:250];M=[];T=[]
        for r,ra,de,m,e in q:
            g=lambda a,c:(lambda x:m[x.argmin()] if x.min()<1.5/3600 else np.nan)(np.hypot((ra-a)*np.cos(np.radians(DE)),de-c));M.append([g(a,c) for a,c in zip(ref[1][i],ref[2][i])]);T.append(g(RA,DE))
        M=np.array(M);T=np.array(T);D=M-np.nanmedian(M,0);z=np.nanmedian(D,1);near=abs(np.nanmedian(M,0)-np.nanmedian(T))<.5;t=T-z;t-=np.nanmedian(t)
        for s,v,w in zip(q,t,D-z[:,None]):print(b,'%.2f'%(float(s[0]['obsjd'])-2400000.5),'star %+.3f'%v,'| %d steady stars of like brightness: scatter %.3f'%(near.sum(),1.48*np.nanmedian(abs(w[near]))))
