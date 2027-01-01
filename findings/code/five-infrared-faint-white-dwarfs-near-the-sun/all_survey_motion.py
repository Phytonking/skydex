import sys,json,math,numpy as np; sys.path[:0]=['run']; from viz import viz
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else float('nan')
N={r['source_id']:r for r in json.load(open('cwd/h.json'))}; out={}
for i in '6544436870884157568 6296306817669089536 6791150512604901120 115609872385172864 3332703070450422912 6743326700305039104'.split():
    r=N[i]; cd=math.cos(math.radians(F(r,'dec'))); P=[]
    add=lambda n,t,a,d,e:P.append((n,t-2017.5,(a-F(r,'ra'))*3600*cd,(d-F(r,'dec'))*3600,e))
    for x in r['ps1']:
        if F(x,'_r')<.9: add('PS1',2000+(F(x,'Epoch')-51544.5)/365.25,F(x,'RAJ2000'),F(x,'DEJ2000'),max(.03,F(x,'e_RAJ2000') if F(x,'e_RAJ2000')==F(x,'e_RAJ2000') else .03))
    for m in r['meas']:
        t=2000+(F(m,'mjd')-51544.5)/365.25; a,d=F(m,'ra'),F(m,'dec'); dt=t-2017.5
        if math.hypot((a-F(r,'ra'))*3600*cd,(d-F(r,'dec'))*3600)<2.5: add('DECam',t,a,d,.05)
    for n,c,ep,rs in (('SDSS','V/154/sdss16',2005,1.5),('UKIDSS','II/319/las9',2008,1.5),('VHS','II/367/vhs_dr5',2012,1.5),('USNO','I/284/out',1980,7),('GaiaDR2','I/345/gaia2',2015.5,1)):
        dt=2017.5-(2000 if n=='USNO' else ep); d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; a=F(r,'ra')-dt*F(r,'pmra')/3.6e6/cd
        try: v=[x for q in viz(c,f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+f"&-c.rs={rs}",3).values() for x in q]
        except Exception as e: print(i,n,'ERR'); continue
        for x in v: 
            if n in('SDSS','UKIDSS','VHS','USNO'): print(i,n,{k:s for k,s in x.items() if s and ('mag' in k.lower() or 'ap3' in k.lower() or k in('ObsDate','Epoch','RA_ICRS','DE_ICRS','RAJ2000','DEJ2000','_r','pmRA','pmDE','class','MLx'))} ,flush=True)
            if n=='SDSS' and x.get('ObsDate'): add('SDSS',float(x['ObsDate']),F(x,'RA_ICRS'),F(x,'DE_ICRS'),.1)
    out[i]=P; A=np.array([p[1:] for p in P]); 
    print('##',i,'Gaia pm',round(F(r,'pmra')),round(F(r,'pmdec')),{n:sum(p[0]==n for p in P) for n in {p[0] for p in P}})
    for p in P:
        if p[0]!='DECam' or len(P)<8: print('   ',p[0],round(p[1]+2017.5,2),'from path',round(p[2]-p[1]*F(r,'pmra')/1000,3),round(p[3]-p[1]*F(r,'pmdec')/1000,3),'from Gaia place',round(p[2],2),round(p[3],2))
    if len(P)>1 and np.ptp(A[:,0])>1:
        D=np.c_[np.ones(len(A)),A[:,0]]/A[:,3:4]; C=np.linalg.inv(D.T@D); px=C@D.T@(A[:,1]/A[:,3]); py=C@D.T@(A[:,2]/A[:,3]); print('   fit without Gaia',round(1000*px[1]),round(1000*py[1]),'±',round(1000*C[1,1]**.5),flush=True)
json.dump(out,open('irf/m.json','w'))
