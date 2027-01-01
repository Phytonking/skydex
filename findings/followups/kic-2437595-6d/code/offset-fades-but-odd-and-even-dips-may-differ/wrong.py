"""The same with 40 wrong start moments, one fit of the star field per quarter: how much does the loss scatter when there is no dip?"""
import glob,numpy as np,place;from multiprocessing import Pool
def go(D):
    r=place.quarter((D,0,4.3,.065));s=r['S'][:,0];C=r['Ch'];N=r['N'];return (N@C@s)/(s@C@s),r['n'],(s@C@s),r['c'][0]
if __name__=='__main__':
    DD=sorted({f.split('_')[-1][:-4] for f in glob.glob('d/k/*.npz')})
    with Pool(6) as p:R=p.map(go,DD,chunksize=1)
    rng=np.random.default_rng(2);w=np.array([r[2] for r in R]);o=np.array([sum(wi*r[0][rng.integers(0,len(r[0]),r[1])].mean() for wi,r in zip(w,R))/w.sum() for _ in range(3000)]);tl=np.average([r[3] for r in R],weights=[r[1] for r in R]);print('no dip: loss %.0f +- %.0f ppm, largest of 3000 %.0f ppm'%(1e6*o.mean()/tl,1e6*o.std()/tl,1e6*o.max()/tl))
