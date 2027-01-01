"""Find, cut out and roughly centre every frame; star images from Makemake. usage: prep.py"""
from lib import *
import pickle
from multiprocessing import Pool
def one(a):
    f=first(load(*a))
    c=np.round(f['c']).astype(int)
    return f if tuple(c)==tuple(f['near']) else first(load(a[0],(c[0],c[1])))   # cut out again around the centroid
def grab(fs,Flo,Fhi,p):
    """two passes: free search, then within a few pixels of the visit's dither track (median of frames with a believable light)"""
    fr=p.map(one,[(f,) for f in fs]); out=[]
    for v in sorted({f['visit'] for f in fr}):
        I=[k for k,f in enumerate(fr) if f['visit']==v]; G=[k for k in I if Flo[fr[k]['filt']]<fr[k]['F']<Fhi[fr[k]['filt']]]
        m=np.median([fr[k]['c'] for k in G],0)
        for k in I:
            f=fr[k]
            if np.hypot(*(f['c']-m))>9 or k not in G:
                h=fits.open(fs[k]);a=h[1].data.astype(float);ok=(h[3].data&BAD)==0;c=np.round(m).astype(int)
                j,i=find(a,np.median(a[ok]),ok,(c[0]-8,c[1]-8),(c[0]+9,c[1]+9)); f=one((fs[k],(i,j)))
            out.append(f)
    return out
if __name__=='__main__':
    with Pool(8) as p:
        lo=dict(F350LP=8300,F606W=6800,F814W=14000);hi=dict(F350LP=9700,F606W=7600,F814W=15500)
        g=grab(sorted(glob.glob('d/flc/*')),lo,hi,p); gt=grab(sorted(glob.glob('d/flt/*')),{k:v*.95 for k,v in lo.items()},hi,p)
        m=grab(sorted(glob.glob('d/mk/*')),dict(F350LP=2e5,F606W=2e5,F814W=2.5e5),dict(F350LP=3e5,F606W=3e5,F814W=3.5e5),p)
    for x in (g,gt): 
        for f in x: print(f['name'],f['filt'],np.round(f['c'],1),round(f['F']))
    print(len(m),'Makemake',min(f['F'] for f in m),max(f['F'] for f in m))
    pickle.dump((g,gt,m),open('d/frames.pkl','wb'))
