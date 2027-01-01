"""Main fit and its variants. python fit.py"""
import numpy as np,sys,csv
from multiprocessing import Pool
from gp import *
J=[('all three, whole colour',dict()),('HARPS alone',dict(use='h')),('ESPRESSO alone',dict(use='e')),('PFS alone',dict(use='p')),('without HARPS',dict(use='ep')),('without ESPRESSO',dict(use='hp')),('without PFS',dict(use='he')),('ESPRESSO with one zero point',dict(split='')),('HARPS zero point split too',dict(split='eh')),('blue (<4900 A)',dict(use='he',col='blue',ecol='eb')),('middle',dict(use='he',col='mid',ecol='em')),('red (>5500 A)',dict(use='he',col='red',ecol='er'))]
def run(j):
    n,a=j; d=load(**a); X=design(d[0],d[3]); b=best(*d,X); H,K=sample(*d,X,b[1]); return n,len(d[0]),H,K
if len(sys.argv)>1: J=[j for j in J if j[0] in sys.argv[1].split(';')]
if __name__=='__main__':
    o=csv.writer(open('fit.csv','w'),lineterminator='\n'); o.writerow('data,nights,Kb,eb,Kc,ec,Kd,ed,Ke,ee,Kf,ef,spot_ms,spot_days,turn_days,smooth'.split(','))
    with Pool(9) as p:
        for n,N,H,K in p.imap(run,J):
            k=K[:,:5]; m,s=k.mean(0),k.std(0); h=np.exp(np.median(H,0)); print(f'{n:26s} {N:4d} nights | '+' '.join('%s %.2f+-%.2f'%(q,a,b) for q,a,b in zip('bcdef',m,s))+' | spots %.1f m/s, life %.0f d, turn %.1f d, smooth %.2f, extra err '%tuple(h[:4])+' '.join('%.2f'%x for x in h[4:]),flush=True)
            o.writerow([n,N]+['%.3f'%x for q in zip(m,s) for x in q]+['%.3f'%x for x in h[:4]])
            if n.startswith('all'): np.save('d/K.npy',K); np.save('d/H.npy',H)
