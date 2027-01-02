"""Clock of the eclipses from ZTF and Gaia brightness (sun-centred times), and eclipse lateness by year."""
import csv,numpy as np
from sunclock import corr
RA,DE=88.001646,32.533247
def data():
    o={}
    for r in csv.DictReader(open('d/ztf.csv')):
        if int(r['catflags'])>=32768 or float(r['chi'])>4:continue
        t=float(r['mjd'])+2400000.5+15/86400;o.setdefault(r['filtercode'],[]).append((t,float(r['mag']),float(r['magerr'])))
    O={}
    for b,x in o.items():
        x=np.array(x);O[b]=(x[:,0]-2457000+corr(x[:,0],RA,DE)+69.184/86400,10**(-.4*(x[:,1]-np.median(x[:,1]))),x[:,2]*.921)
    return O
if __name__=='__main__':
    O=data()
    for b,(t,f,e) in O.items():print(b,len(t),t.min(),t.max(),np.std(f))
    P=2.3980048;best=[]
    for T0 in np.arange(0,P,.005):
        c=0
        for b,(t,f,e) in O.items():
            x=((t-1800-T0+P/2)%P)-P/2;m=abs(x)<.13;c+=(np.median(f[~m])-f[m].mean())*np.sqrt(m.sum())
        best.append((c,T0+1800))
    print(sorted(best)[-5:])
