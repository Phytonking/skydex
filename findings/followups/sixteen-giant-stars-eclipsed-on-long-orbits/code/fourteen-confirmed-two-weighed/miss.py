"""The eclipse of Gaia DR4 209705935757083264 that the finding does not list: every pass since 2012, ASAS-SN and ZTF nights within 1.5 days."""
import numpy as np
from astropy.time import Time
from refine import prep
d=prep('s06');P,T=150.385,-91.47+.531*150.377
for n in range(-8,32):
    k=abs(d.t-T-n*P)<1.3
    if k.sum():print(Time(T+n*P+2457000,format='jd').iso[:10],' '.join('%s %.2f'%(a,b) for a,b in zip(d.s[k],d.m[k])))
m=T+np.ceil((4412-T)/P)*P;print('next',Time(m+2457000,format='jd').iso[:16],Time(m+P+2457000,format='jd').iso[:16])
