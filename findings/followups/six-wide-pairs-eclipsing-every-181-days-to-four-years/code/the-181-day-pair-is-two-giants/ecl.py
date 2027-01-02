"""Eclipse by eclipse: middle loss of light (magnitudes) near every predicted eclipse, per instrument, and the clock measured again per eclipse group."""
import numpy as np
from shape import star,full
from astropy.time import Time
s=star();q=full(np.genfromtxt('c_shape.csv',delimiter=',')[0][1:],len(s.B));P,T=q[0],q[1];T2=s.conj2(q)
print('nights',len(s.t),{b:len(i) for b,i in zip(s.B,s.ix)})
base={}
ph=((s.t-T)/P)%1;out=~((ph<.05)|(ph>.95)|(abs(ph-(T2-T)/P)<.07))
for b,i in zip(s.B,s.ix):base[b]=np.median(s.m[i][out[i]])
n=dict(first=set(),second=set())
for nm,c,h in(('first',T,3.),('second',T2,4.5)):
    for E in range(-24,20):
        m=c+E*P;o=[]
        for b,i in zip(s.B,s.ix):
            k=i[abs(s.t[i]-m)<h]
            if len(k):
                d=np.median(s.m[k])-base[b];o.append('%s %.2f (%d)'%(b,d,len(k)))
                if d>.2:n[nm].add(E)
        if o:print(nm,Time(m+2457000,format='jd').iso[:10],' '.join(o))
print('eclipses seen at least 0.2 mag deep:',{k:len(v) for k,v in n.items()})
k=out;print('largest loss on a night outside both eclipses, ZTF:',[(b,round(float(np.sort(s.m[i][out[i]]-base[b])[-3]),3)) for b,i in zip(s.B,s.ix) if b[0]=='Z'])
