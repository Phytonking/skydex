"""Control: the same timing, same sectors, same code, on other eclipsing stars within 2 degrees. Does any drift within a sector?"""
import pickle,csv,os,sys,requests,zipfile,io,numpy as np
from multiprocessing import Pool
import lc,times
def one(a):
    i,ra,de,P,s=a;d=f'd/c_{i}';f=f'{d}/d/tc/{s}'
    try:
        if not os.path.isdir(f):
            z=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=ra,dec=de,x=11,y=11,sector=s),timeout=100).content;os.makedirs(f);zipfile.ZipFile(io.BytesIO(z)).extractall(f)
        here=os.getcwd();os.chdir(d);lc.RA,lc.DE=ra,de;times.P=P
        try:
            # place of the deeper eclipse from the data
            t,y,b=lc.raw(s,1.5);y=y/np.median(y);ph=(t/P)%1;h=np.array([np.median(y[(abs((ph-c+.5)%1-.5)<.02)]) for c in np.linspace(0,1,100)]);times.T0=np.linspace(0,1,100)[np.nanargmin(h)]*P
            n=max(1,int(round(2.4/P)));o=times.run(s,1.5,n)
        finally:os.chdir(here)
        pickle.dump(o[:5],open(f'd/c_{i}_{s}.pkl','wb'));x=(o[2]-o[2].mean());A=np.c_[np.ones(len(x)),x];c=np.linalg.lstsq(A,o[3],rcond=None)[0];return i,P,s,c[1]*25,o[3].std(),o[4].mean(),o[5],len(x)
    except Exception as e:return i,P,s,np.nan,0,0,0,str(e)[:90]
if __name__=='__main__':
    R=[r for r in csv.DictReader(open('ctrl.csv')) if r['source_id']!='5975971350526917376'][:9]
    J=[(r['source_id'],float(r['ra']),float(r['dec']),float(r['period']),s) for r in R for s in(91,66,12)]
    with Pool(4) as p:
        for o in p.imap(one,J,1):print('%s period %.4f d sector %d: drift over 25 days %+.2f min, scatter of blocks %.2f, formal error %.3f, noise %.4f, blocks %s'%o,flush=True)
