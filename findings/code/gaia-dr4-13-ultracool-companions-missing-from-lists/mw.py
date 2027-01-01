import json,glob,numpy as np; from scipy.spatial import cKDTree
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
S={}
for p in glob.glob('byw/h/*.json'):
    for r in json.load(open(p)): S[r['source_id']]=r
S=list(S.values()); D={}
for p in glob.glob('new4/q/*.json')+glob.glob('new4/w/*.json'):
    for r in json.load(open(p)): D[r['source_id']]=r
D=[r for r in D.values()]; print('hosts',len(S),'dwarfs',len(D))
ok=[r for r in D if F(r,'visibility_periods_used')>=12 and F(r,'ruwe')<1.8 and np.hypot(F(r,'pmra'),F(r,'pmdec'))>30 and F(r,'parallax_error')<1.5]; print('clean dwarfs pm>30',len(ok))
h={k:np.array([F(r,k) for r in S]) for k in('ra','dec','pmra','pmdec','parallax','parallax_error','phot_g_mean_mag','bp_rp','ruwe')}
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
T=cKDTree(V(h['ra'],h['dec'])); HM=h['phot_g_mean_mag']+5*np.log10(h['parallax'])-10; mass=np.interp(HM,[2,4,5,6,7.5,9,10.5,12,14,16],[1.6,1.1,.95,.8,.65,.5,.35,.2,.11,.08])
def run(shift,save=False):
    out=[]
    for r in ok:
        a,d,p,ep,x,ex,y,ey,g=[F(r,k) for k in('ra','dec','parallax','parallax_error','pmra','pmra_error','pmdec','pmdec_error','phot_g_mean_mag')]
        d2=d+shift
        if abs(d2)>89: continue
        for i in T.query_ball_point(V(a,d2)[0],np.radians(20000*p/1000/3600*1.0)):
            H=h['parallax'][i]; Gh=h['phot_g_mean_mag'][i]
            if S[i]['source_id']==r['source_id'] or Gh>=g: continue
            sep=np.degrees(2*np.arcsin(np.linalg.norm(V(a,d2)[0]-T.data[i])/2))*3600; au=sep*1000/H
            if au>20000 or sep<.5: continue
            dp=abs(p-H); ep2=np.hypot(ep*1.1,h['parallax_error'][i])
            if dp>3*ep2 and dp>.03*H: continue
            if dp>4*ep2+.02*H: continue
            # rotate host motion to dwarf position is < tiny here
            dv=4.74*np.hypot(x-h['pmra'][i],y-h['pmdec'][i])/H; ev=4.74*np.hypot(ex,ey)/H; ve=42.1*np.sqrt((mass[i]+.06)/au)
            if dv>ve+2*ev+(.3 if au<1000 else 0): continue
            out.append(dict(d=r,h=S[i],sep=sep,au=au,dv=dv,ev=ev,ve=ve,MG=g+5*np.log10(H)-10))
    return out
R=run(0); print('real',len(R),'dwarfs',len({x['d']['source_id'] for x in R}))
b=[0,500,1000,2000,5000,10000,20000]
c=lambda X:np.histogram([x['au'] for x in X],b)[0]
print(b); print('real  ',c(R)); print('shift ',np.mean([c(run(s)) for s in(1,-1,2,-2)],0)); json.dump(R,open('new4/mw.json','w'))
