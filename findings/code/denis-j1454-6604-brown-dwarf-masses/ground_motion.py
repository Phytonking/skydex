import sys,json,math,csv,numpy as np; sys.argv=['x']; sys.path.insert(0,'lib'); exec(open('img/f.py').read().split("print('B epochs")[0]); from aip_tap import aq
S=aq("select pmra,pmdec,phot_g_mean_mag from gaiadr4.gaia_source where ra between 223.3 and 223.75 and dec between -66.17 and -65.99 and phot_g_mean_mag between 13 and 18.5 and pmra is not null and ruwe<1.3"); z=np.array([(float(r['pmra']),float(r['pmdec'])) for r in S]); print('field stars',len(z),np.median(z,0),np.std(z,0)/len(z)**.5); z=z[(abs(z-np.median(z,0))<15).all(1)]; shift=z.mean(0); print('mean',shift, 'scatter/sqrt(10)',z.std(0)/10**.5)
R=np.load('img/post.npy'); import orbit as O; rng=np.random.default_rng(2); R=R[rng.choice(len(R),20000)]; t=np.linspace(2009.32,2013.26,12)-2017.5; be=.137/1.137; pa=math.radians(125.1); obs=564.8*np.array([math.sin(pa),math.cos(pa)])+shift
V=np.array([[r[10+j]-(r[3]-be)*np.polyfit(t,O.orbit_cols(dict(t=t,psi=np.full(12,p)),r[0],r[1],r[2])@r[13:17],1)[0] for j,p in((0,math.pi/2),(1,0.))] for r in R])
w=np.exp(-.5*(((V-obs)/6)**2).sum(1)); i=rng.choice(len(R),20000,p=w/w.sum()); print('obs abs',obs.round(1),'pred 95%',np.percentile(V,[2.5,50,97.5],axis=0).round(1).tolist(),'eff',(w.sum()**2/(w**2).sum()).round())
out={}
for n,k,u in(('period_yr',0,1),('eccentricity',1,1),('periastron_yr',2,1),('semi_major_axis_au',4,1),('inclination_deg',5,1),('total_mass_MJ',6,1047.6),('mass_B_MJ',7,1047.6),('mass_A_MJ',8,1047.6),('parallax_mas',9,1)):
    a=np.percentile(R[:,k]*u,[2.5,16,50,84,97.5]).round(2); b=np.percentile(R[i,k]*u,[2.5,16,50,84,97.5]).round(2); out[n]=(a,b); print(n,a,b)
print('P(B<72 MJ)',np.mean(R[i,7]*1047.6<72),'P(A<75)',np.mean(R[i,8]*1047.6<75))
with open('img/orbit.csv','w') as h:
    c=csv.writer(h); c.writerow(['quantity','data','p2.5','p16','p50','p84','p97.5'])
    for n,(a,b) in out.items(): c.writerow([n,'Gaia and Hubble',*a]); c.writerow([n,'with 2009-2013 ground motion',*b])
# curve of the bright star: straight-line part of the curved fit removed, scans within 45 deg of the direction to the faint object
W=1/np.hypot(A['s'],.5); X=O.base(A,2); c,_=O.lsq(X,A['y'],W); u=math.atan2(c[5],c[6]); k=np.cos(A['psi']-u); m=abs(k)>.7; y=(A['y']-X[:,:5]@c[:5])
with open('img/chart.csv','w') as h:
    q=csv.writer(h); q.writerow(['group','year','shift_mas'])
    for a,b in zip(A['t'][m]+2017.5,(y/k)[m]): q.writerow(['Gaia visits',round(a,3),round(b,2)])
    for a in np.linspace(-2.5,2.5,41): q.writerow(['Steady pull, 9.0 mas per year squared',round(a+2017.5,3),round(math.hypot(*c[5:7])*a*a,2)])
print(m.sum(),'points, accel',2*math.hypot(*c[5:7]),'PA',math.degrees(u)%360)
H=json.load(open('img/d.json'))
with open('img/hubble.csv','w') as h:
    q=csv.writer(h); q.writerow(['filter','year','east_mas','north_mas','error_mas','separation_mas','position_angle_deg','magnitude_difference','error_mag'])
    for r in H: q.writerow([r['f'],round(r['t'],3),round(r['dE'],1),round(r['dN'],1),round(r['err'],1),round(math.hypot(r['dE'],r['dN']),1),round(math.degrees(math.atan2(r['dE'],r['dN']))%360,1),round(r['dmag'],2),round(r['edm'],2)])
