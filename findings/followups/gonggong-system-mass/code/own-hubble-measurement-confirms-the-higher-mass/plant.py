"""Planted moons: real moon taken off, a fake one put in at the same distance at other angles (made with the OTHER star image), then fitted. usage: plant.py"""
from two import *
T=pickle.load(open('d/two.pkl','rb')); NA=18
def one(a):
    v,k,tag=a; rng=np.random.default_rng([k,int(v[-1]),len(tag)]); s=T['M'][v]; r=np.hypot(*s.d); th0=np.arctan2(s.d[0],s.d[1]); th=th0+2*np.pi*(k+1)/(NA+1)+rng.uniform(-.1,.1); d=r*np.array([np.sin(th),np.cos(th)])
    if np.hypot(*(d-s.d))<130: return None
    Cin=T['CG'][v] if tag=='M' else P; Cfit=P if tag=='M' else T['CG'][v]; fr=[]
    for f in s.fr:
        h=dict(f); q=s.q[f['filt']]; o=f['iJ']@d; sat=ev(Cin[f['filt']],f['X']-f['c'][0]-o[0],f['Y']-f['c'][1]-o[1]); qi=.009 if f['filt']!='F814W' else .006
        h['d']=f['d']-f['F']*q*s.sat(f)+rng.poisson(np.maximum(f['F']*qi*sat,0)); fr.append(h)
    x=Visit(fr,Cfit,BS).fit(); x.fit(d+rng.normal(0,15,2),n=8)
    along=d/r; across=np.array([-along[1],along[0]]); z=x.d-d
    return v,tag,k,z[0],z[1],z@along,z@across,x.q['F350LP']/.009,[w for a,w in x.q.items() if a!='F350LP'][0]/(.006 if 'F814W' in x.q else .009)
if __name__=='__main__':
    import time
    t=time.time()
    with Pool(9) as p: r=[x for x in p.map(one,[(v,k,t2) for t2 in ('M','G') for v in D for k in range(NA)],chunksize=1) if x]
    pickle.dump(r,open('d/plant.pkl','wb'))
    with open('planted.csv','w') as o:
        o.write('star_image,date,angle,east_miss,north_miss,along_miss,across_miss,light_F350LP,light_other\n')
        for x in r: o.write(f"{x[1]},{D[x[0]]},{x[2]},"+','.join('%.2f'%y for y in x[3:])+'\n')
    for tag in 'MG':
        for v in D:
            a=np.array([x[3:] for x in r if x[0]==v and x[1]==tag]); print(tag,D[v],len(a),'mean E N %.1f %.1f'%tuple(a[:,:2].mean(0)),'rms E N %.1f %.1f'%tuple(np.sqrt((a[:,:2]**2).mean(0))),'along mean %.1f rms %.1f across mean %.1f rms %.1f'%(a[:,2].mean(),np.sqrt((a[:,2]**2).mean()),a[:,3].mean(),np.sqrt((a[:,3]**2).mean())),'light %.2f %.2f'%tuple(np.median(a[:,4:],0)),'max miss %.0f'%np.hypot(a[:,0],a[:,1]).max())
    print(time.time()-t)
