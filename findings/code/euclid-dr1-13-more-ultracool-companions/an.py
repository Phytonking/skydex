import json,glob,csv,numpy as np
A=list(csv.DictReader(open('bd2/hostA.csv'))); nA=len(A); L=A+[r for r in csv.DictReader(open('bd/host.csv')) if float(r['pmra'])**2+float(r['pmdec'])**2>3600]; n=len(L); H={}
for i,r in enumerate(L): H[r['source_id']]=(float(r['parallax']),float(r['phot_g_mean_mag'] or 'nan'),float(r['pmra']),float(r['pmdec']),'A' if i<nA else 'B')
ab=lambda x:23.9-2.5*np.log10(x) if x and x==x and x>0 else np.nan
def ok(v,j,MJ,mu): vj=v-j; return -3.25<mu<-2.5 and vj>3.0 and 11.5<MJ<18.5 and abs(MJ-np.interp(vj,[2.8,3.2,3.6,4.0,4.5,5.5],[12.0,13.0,14.0,15.0,15.6,16.5]))<1.3
R={};cov=set()
for f in glob.glob('bd2/o/*.json'):
    d=json.load(open(f)); cov|=set(d['cov'])
    for c in d['c']:
        mu=c['mumax_minus_mag']
        if mu is None or not -3.25<mu<-2.5 or c['ellipticity'] is None or c['ellipticity']>.25 or (c['spurious_prob'] or 0)>.5: continue
        v,y,j,h=(ab(c[k]) for k in 'vyjh')
        if not(-.3<y-j<1.6 and -1<j-h<.75): continue
        for s,fk,sep in c['hosts']:
            p,G,pa,pd,st=H[s]; MJ=j+5*np.log10(p)-10
            if ok(v,j,MJ,mu): R[(s,fk,c['object_id'])]=dict(s=s,fk=fk,set=st,sep=sep,au=sep*1000/p,plx=p,G=G,pm=(pa,pd),v=v,y=y,j=j,h=h,MJ=MJ,mu=mu,ra=c['ra'],dec=c['dec'],gid=c['gaia_id'],oid=c['object_id'])
R=list(R.values()); print('covered A real/fake',sum(i<nA for i in cov),sum(n<=i<n+nA for i in cov),'B',sum(nA<=i<n for i in cov),sum(i>=n+nA for i in cov))
for st in 'AB':
    for a,b in((1,5),(5,10),(10,20),(20,40),(40,60),(60,120),(120,300)): print(st,a,b,[sum(r['set']==st and r['fk']==k and a<=r['sep']<b for r in R) for k in(0,1)])
json.dump(R,open('bd2/cand.json','w')); print(len(R),'pairs',len({r['oid'] for r in R}),'objects')
