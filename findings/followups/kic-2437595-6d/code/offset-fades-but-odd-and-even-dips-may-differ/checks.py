"""Loss of light on the target with other clocks: odd and even dips, half an orbit later, two halves of the mission, 60 wrong start moments."""
import glob,numpy as np,place;from multiprocessing import Pool
DD=sorted({f.split('_')[-1][:-4] for f in glob.glob('d/k/*.npz')});P0,T00=place.P,place.T0
def go(a):
    nm,P,T0,D=a;place.P,place.T0=P,T0
    try:r=place.quarter((D,0,4.3,.065))
    except Exception:return None
    s=r['S'][:,0];return nm,s@r['Ci']@r['L'],s@r['Ci']@s,r['c'][0],r['n']
if __name__=='__main__':
    J=[('dips',P0,T00),('odd',2*P0,T00+P0),('even',2*P0,T00),('half an orbit later',P0,T00+P0/2)];J=[(*j,D) for j in J for D in DD]
    with Pool(6) as p:R=[r for r in p.map(go,J,chunksize=1) if r]
    def out(nm,R):
        n=sum(r[1] for r in R);d=sum(r[2] for r in R);tl=np.average([r[3] for r in R],weights=[r[4] for r in R]);print('%-22s %5.0f +- %3.0f ppm (%d)'%(nm,1e6*n/d/tl,1e6*d**-.5/tl,sum(r[4] for r in R)))
    for nm in('dips','odd','even','half an orbit later'):out(nm,[r for r in R if r[0]==nm])
    a=[r for r in R if r[0]=='dips'];out('first half',a[:8]);out('second half',a[8:])
