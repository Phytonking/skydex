"""My own orbit search in the Gaia DR4 passes: does the path of the star need an orbit, and which one? Same search on other stars of the set."""
import csv,glob,os,sys,numpy as np
from multiprocessing import Pool
from orbit import reduce_epochs,fit,base,lsq,period_scan
csv.field_size_limit(10**9);T='3776038734433750784'
def one(i):
    d=reduce_epochs(list(csv.DictReader(open(f'd/ea/{i}.csv'))))
    if d is None:return i,None
    w=1/d['s'];n=len(d['y']);b=fit(d,npeak=4)
    if b is None:return i,None
    k=max(1,b['chi2']/(n-12));c=[lsq(base(d,o),d['y'],w)[1] for o in(1,2,3)];return i,(n,b['P']*365.25,b['e'],b['a0'],b['inc'],b['plx'],(c[0]-b['chi2'])/k,(c[1]-b['chi2'])/k,c[0]/(n-5),b['chi2']/(n-12))
def null(s):   # a single star at the same passes, with the scatter really seen: how often does the search gain as much?
    d=reduce_epochs(list(csv.DictReader(open(f'd/ea/{T}.csv'))));r=np.random.default_rng(1000+s);w=1/d['s'];B=base(d);p,c=lsq(B,d['y'],w);b0=fit(d,npeak=4);k=max(1,b0['chi2']/(len(w)-12))**.5;d=dict(d,y=B@p+r.normal(0,d['s']*k));b=fit(d,npeak=4);return (lsq(B,d['y'],w)[1]-b['chi2'])/max(1,b['chi2']/(len(w)-12))
if __name__=='__main__':
    ids=[os.path.basename(f)[:-4] for f in glob.glob('d/ea/*.csv') if open(f).read().endswith('\n')]
    with Pool(9) as p:
        R=dict(p.map(one,ids,chunksize=1));o=R[T];print('star: passes %d P %.0f d e %.2f size %.3f mas tilt %.0f parallax %.3f | gain over straight path %.1f, over bent path %.1f | scatter %.2f -> %.2f'%o)
        g=sorted([(v[6],i) for i,v in R.items() if v and i!=T],reverse=True);S={r['gaia_dr3'] for r in csv.DictReader(open('entry/stars.csv'))};print('same search on',len(g),'other stars,',sum(i in S for _,i in g),'of them lithium stars: largest gains',[(round(a,1),i) for a,i in g[:6]],'median %.1f'%np.median([a for a,_ in g]))
        x=np.array(p.map(null,range(120)));print('120 invented single stars at the same passes: largest gain %.1f, as large as the star %d'%(x.max(),(x>=o[6]).sum()))
    r=np.random.default_rng(1);n=200000;P=r.normal(1850.7,471.6,n)/365.25;a=r.normal(.4433,.0721,n)/r.normal(.3514,.0385,n);ok=(P>1.5)&(a>0);f=a[ok]**3/P[ok]**2;m=np.ones(len(f))
    for _ in range(300):m=(f*(.75+m)**2)**(1/3)
    print('companion from Gaia\'s catalogue orbit and its errors, star of 0.75 Suns, no light from the companion: %.2f (68%%: %.2f to %.2f; 95%%: %.2f to %.2f)'%tuple(np.percentile(m,[50,16,84,2.5,97.5])))
