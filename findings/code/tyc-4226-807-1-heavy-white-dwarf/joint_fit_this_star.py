import json,sys,math,numpy as np; sys.path[:0]=['lib','wob','hvy','tri']; import importlib.util as U
def L(n,p): s=U.spec_from_file_location(n,p); m=U.module_from_spec(s); sys.modules[n]=m; s.loader.exec_module(m); return m
h=L('tri_h','tri/h.py'); P=L('tri_p','tri/predict.py'); src=open('tri/predict.py').read()
import csv
def rv(i):
    R={r['transit_id']:(2010+float(r['obs_time_rv'])/365.25-2017.5,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in csv.DictReader(open(f'dk/rvc/{i}_EPOCH_PARAMETERS_RVS_SINGLE.csv')) if r['rv_validity_flag']=='true' and r['radial_velocity'] and r['radial_velocity_error']}
    return np.array(sorted(R.values()))
from f import mass,rvshape; O=h.O
def run(i,P0,e0,m1):
    d=O.reduce_epochs(h.rows(i)); s=np.hypot(d['s'],.06); R=rv(i); e=np.hypot(R[:,2],.3); rng=np.random.default_rng(2)
    for name,keep in(('all velocities',np.ones(len(R),bool)),):
        for free in(False,True):
            B=[]
            for ph in(0,.25,.5,.75):
                M=np.hstack([O.base(d,1),O.orbit_cols(d,P0,e0,ph*P0)]); c=h.rob(M,d['y'],s)[0]
                for sg in(1,-1):
                    r=h.joint(d,s,R[keep],e[keep],(P0,e0,ph*P0,c),free,sg)
                    if r: B.append(r)
            r=min(B,key=lambda r:r['tot']); wr=min(x['tot'] for x in B if x['sg']!=r['sg']); X=np.array(r['x']); C0=np.array(r['C']); kp=[0,3,4,5,6,7,8,9,10,11,12,13]; C=np.zeros((14,14)); C[np.ix_(kp,kp)]=np.linalg.inv(np.linalg.inv(C0)[np.ix_(kp,kp)]); D=[]   # e and time of closest approach held: for a round orbit they only trade places
            sc=max(1,r['cz']/(len(R)-3),r['cr']/(len(d['t'])-12))
            for y in rng.multivariate_normal(X,(C+C.T)/2*sc,3000,check_valid='ignore'):
                if not free: y[13]=1
                a,inc=O.campbell(*y[8:12]); si=math.sin(math.radians(inc)); PP=math.exp(y[0]); m=rng.normal(m1,.07*m1); K=2*math.pi*(a/y[5])/y[13]*si/PP*4.74047/math.sqrt(1-y[1]**2); D.append((mass(a/y[13],PP,y[5],m),PP*365.25,y[1],inc,y[13],y[5],K))
            D=np.array(D,float); print(i,'q free' if free else 'dark','positions %.1f/%d velocities %.1f/%d total %.1f wrong sign %.1f'%(r['cr'],len(d['t']),r['cz'],len(R),r['tot'],wr))
            for n,c in zip(('m2','P d','e','inc','q','plx','K'),np.nanpercentile(D,[2.5,16,50,84,97.5],axis=0).T): print('   ',n,np.round(c,3))
    s0=O.base(d,1); json.dump([[float(a) for a in X],r['K'],r['sg'],r['P'],r['e'],r['T']],open('dk/j.json','w')); print('   best m2 %.3f'%mass(r['a']/r['q'],r['P'],r['plx'],m1)); print('   no orbit: positions %.0f'%h.rob(s0,d['y'],s)[1].__pow__(2).__truediv__(s**2).sum(),'constant velocity %.0f'%h.con(R[:,1],e)[0])
run('2257234978838986752',360.94/365.25,.02,1.16)
