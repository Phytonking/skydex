import csv,numpy as np
from look import fold,P,T0
def load(s='6543142367741479552'):
    R=[r for r in csv.DictReader(l for l in open(f'd/as/{s}.csv') if not l.startswith('#'))];o=[]
    for r in R:
        try:o.append((float(r['bjd'])-2457000,float(r['flux']),float(r['flux_err']),r['camera'],r['band'],int(r['quality']),r['aperture'],r['curve']))
        except ValueError:pass
    return o
if __name__=='__main__':
    O=load();from collections import Counter
    print(len(O),Counter((o[4],o[6],o[7]) for o in O),Counter(o[5] for o in O).most_common(6));
    O=[o for o in O if 0<o[2]<50];t=np.array([o[0] for o in O]);f=np.array([o[1] for o in O]);e=np.array([o[2] for o in O]);c=np.array([o[3]+o[4] for o in O]);b=np.array([o[4] for o in O])
    y=np.full(len(t),np.nan)
    for k in np.unique(c):
        i=c==k;y[i]=f[i]/np.median(f[i])
    for bb in np.unique(b):
        i=(b==bb)&(abs(y-1)<.5);print(bb,i.sum(),t[i].min(),t[i].max(),'noise',1.48*np.median(abs(y[i]-1)),'err',np.median((e/f)[i]));fold(t[i],y[i],bb)
