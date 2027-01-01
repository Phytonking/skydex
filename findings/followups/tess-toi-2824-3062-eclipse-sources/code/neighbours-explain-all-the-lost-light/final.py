"""Is there room for a dip of the target itself? Total lost light minus what the neighbour's own eclipse takes; coming eclipses (the entry's clock); chart points"""
import csv,numpy as np,datetime as dt
from scipy.stats import truncnorm
from gaia import S
from clock import corr
# total lost light (tess.txt), eclipse depth of the neighbour (gaia.txt), light ratio in the TESS band and in Gaia RP
for k,nm,tot,et,d,ed,r,rp in (('a','TOI-2824',.523,.029,.0932,.0024,.0599,3042/49607),('b','TOI-3062',.999,.026,.179,.0070,.0560,2087/34132)):
    for lab,q in (('TESS-band ratio',r),('RP ratio',rp)):
        x=100*d*q; ex=x*np.hypot(ed/d,.05); m=tot-x; s=np.hypot(et,ex); print('%s %s: neighbour takes %.3f +- %.3f, left for the target %.3f +- %.3f, own dip below %.3f %% (95%%, dips only)'%(nm,lab,x,ex,m,s,truncnorm.ppf(.95,-m/s,np.inf,m,s)))
    c=S[k]; ra,de=dict(a=(117.67842,-28.32178),b=(153.6750,-55.37787))[k]; n0=int(np.ceil((4408.5-c['T'])/c['P'])); o=[]
    for n in range(n0,n0+8): t=c['T']+n*c['P']; u=t-corr(t+2457000,ra,de)-69.2/86400; o.append((dt.datetime(2014,12,8,12)+dt.timedelta(days=u)).strftime('%d %b %H:%M'))
    print('  eclipses on Earth, UTC:',o)
    R=np.load(f'd/res_{k}.npy'); w=open(f'p_{k}.csv','w'); w.write('sector,total\n'); [w.write('%d,%.3f\n'%(v[0],v[4])) for v in R]; w.close(); w=open(f'p_{k}line.csv','w'); w.write('sector,expected\n5,%.3f\n113,%.3f\n'%(100*d*r,100*d*r)); w.close()
