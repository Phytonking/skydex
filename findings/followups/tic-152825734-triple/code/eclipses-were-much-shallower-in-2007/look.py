"""Fold on the pair's period and print medians near both eclipses."""
import numpy as np,csv
P,T0=1.0842053,3233.424612
def fold(t,y,lab,P=P,step=.0125):
    p=((t-T0)/P+.25)%1-.25
    for c in(0,.5):
        print(lab,'B' if c else 'A',end=' ')
        for a in np.arange(-.0875,.088,step):
            k=(p-c>=a)&(p-c<a+step);print('%+.3f:%.3f(%d)'%(a+step/2,np.nanmedian(y[k]) if k.sum() else np.nan,k.sum()),end=' ')
        print()
if __name__=='__main__':
    W=np.load('d/w.npz');r=W['R'][0];t=W['t'];k=np.isfinite(r)&(abs(r)<.5);fold(t[k],r[k]-np.median(r[k]),'WASP')
    rows=[l for l in open('d/as/6543142367741479552.csv') if not l.startswith('#')];R=list(csv.DictReader(rows));print(R[0])
