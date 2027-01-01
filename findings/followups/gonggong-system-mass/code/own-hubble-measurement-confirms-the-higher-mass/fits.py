"""Masses from my places. usage: fits.py"""
from orbit import *
from multiprocessing import Pool
pl=pickle.load(open('d/plant.pkl','rb')); va=pickle.load(open('d/variants.pkl','rb')); D=dict(idmg10='2017-10-03',idmg11='2017-10-11',idmg12='2017-10-18',idmg13='2017-12-05',idx704='2019-07-24',idx705='2019-07-30',idx706='2019-08-12')
def pcov(v,tag='M'): # error from the planted moons, along and across the line to the moon, turned to east/north
    a=np.array([x[5:7] for x in pl if x[0]==v and x[1]==tag]); d=[x for x in va if x[0]=='main' and x[1]==v][0][2]; u=d/np.hypot(*d);U=np.array([u,[-u[1],u[0]]]); S=np.diag((a**2).mean(0)); return U.T@S@U
main={x[1]:x for x in va if x[0]=='main'}
def rows(name):
    out=[]
    for x in va:
        if x[0]!=name: continue
        C=pcov(x[1],'G' if name=='own star image' else 'M')
        if name in ('F350LP only','F606W/F814W only','odd frames','even frames'): C=C*np.trace(x[4])/np.trace(main[x[1]][4])   # fewer frames: scaled by the formal errors
        out.append((D[x[1]],*x[2],C))
    return out
ent=[]
for r in csv.DictReader(open('entry/positions.csv')):
    y=np.array([float(r['east_mas']),float(r['north_mas'])]);u=y/np.hypot(*y);U=np.eye(2) if r['error_axes']=='east/north' else np.array([u,[-u[1],u[0]]]); ent.append((r['date'],*y,U.T@np.diag([float(r['error_1_mas'])**2,float(r['error_2_mas'])**2])@U,r['filters']))
A=rows('main')
sets={'entry places (code check)':[e[:4] for e in ent if e[4]=='all'],'MAIN':OLD+A,'without 2009 and 2010':A,'2009, 2010 and 2017':OLD+A[:4],'2009, 2010 and 2019':OLD+A[4:]}
for r in A: sets['without '+r[0]]=OLD+[x for x in A if x is not r]
for n in sorted({x[0] for x in va}-{'main'}): sets[n]=OLD+rows(n)
def mirror(d,p):
    """the other sense: pole mirrored in the plane of the sky (mean line of sight), 24 phases and 6 pericentres"""
    z=np.array([np.cos(p[5])*np.cos(p[4]),np.cos(p[5])*np.sin(p[4]),np.sin(p[5])]); l=np.mean([np.cross(b[0],b[1]) for b in d.B],0);l/=np.linalg.norm(l); z=-(z-2*(z@l)*l); S=[]
    for s in (1,-1):
        y=s*z
        for ph in np.arange(0,2*np.pi,.26):
            for w in np.arange(0,2*np.pi,.5): e=np.hypot(p[2],p[3]); q=np.array([p[0],p[1],e*np.cos(w),e*np.sin(w),np.arctan2(y[1],y[0]),np.arcsin(y[2]),ph]); S.append((np.sum(d.res(q)**2),q))
    return [q for _,q in sorted(S,key=lambda x:x[0])[:12]]
def go(k,P0=(24,26.5),n=4000,top=25):
    d=Data(sets[k]); B=[]
    st=scan(d,P0,n=n,top=top); b=min((summary(d.solve(p)) for p in st),key=lambda s:s['chi2']); 
    for p in st+mirror(d,b['p']):
        r=d.solve(p); s=summary(r); B.append(s)
    B.sort(key=lambda s:s['chi2']); return k,len(sets[k]),B
def sense(s): # seen from the Earth: does the moon go the way Kiss call prograde? pole toward (+) or away from Earth
    z=np.array([np.cos(s['p'][5])*np.cos(s['p'][4]),np.cos(s['p'][5])*np.sin(s['p'][4]),np.sin(s['p'][5])]); return 'N' if z[2]>0 else 'S'
if __name__=='__main__':
    with Pool(9) as p: R=p.map(go,list(sets),chunksize=1)
    with open('masses.csv','w') as o:
        o.write('data,sense,chi2,dof,mass_1e21kg,err,period_d,a_km,e,pole_lon,pole_lat\n')
        for k,n,B in R:
            for w in 'NS':
                C=[s for s in B if sense(s)==w and s['e']<.95]
                if C: s=C[0]; o.write(f"{k},{w},{s['chi2']:.1f},{2*n-7},{s['M']:.3f},{s['eM']:.3f},{s['P']:.4f},{s['a']:.0f},{s['e']:.3f},{s['lon']:.0f},{s['lat']:.0f}\n")
    pickle.dump(R,open('d/fits.pkl','wb')); print(open('masses.csv').read())
