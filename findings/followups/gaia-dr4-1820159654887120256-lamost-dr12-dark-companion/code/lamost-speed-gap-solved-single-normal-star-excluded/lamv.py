"""Speeds of stars on the same LAMOST plate against Gaia's: my own line matching, with one good cool giant of the plate as pattern, blue and red arm apart."""
import csv,sys,numpy as np
from astropy.io import fits
C=299792.458;T='1046711178'
def rd(i):
    d=fits.getdata(f'd/lam/{i}.fits.gz')[0];f,v,w=(np.array(d[n],float) for n in('FLUX','IVAR','WAVELENGTH'));return np.log(w),f,v,np.array(d['ORMASK'])
def norm(f,v,n=75):
    k=np.ones(2*n+1);g=(f>0)&(v>0);f=np.where(g,f,0.);s=np.convolve(f,k,'same')/np.maximum(np.convolve(g*1.,k,'same'),1);return np.where(g&(s>0),f/np.where(s>0,s,1),1.)-1
ARM={'blue':(4200,5700),'red':(6000,6800),'infrared':(8400,8850),'mg':(5000,5500),'fe':(5200,5700)}
def shift(a,b,lo,hi,g=np.arange(-500,501,5.)):   # a against b: speed of a minus speed of b
    la,fa=a;lb,fb=b;m=(la>np.log(lo))&(la<np.log(hi));y=fa[m]-fa[m].mean();c=[]
    for x in g:
        z=np.interp(la[m]-x/C,lb,fb);z=z-z.mean();c.append((y*z).sum()/np.sqrt((y*y).sum()*(z*z).sum()))
    c=np.array(c);j=int(np.clip(c.argmax(),2,len(g)-3));p=np.polyfit(g[j-2:j+3]-g[j],c[j-2:j+3],2);return g[j]-p[1]/2/p[0],c[j]
if __name__=='__main__':
    G=list(csv.DictReader(open('d/field.csv')));ga=np.array([[float(r['ra']),float(r['dec'])] for r in G]);H=[r for r in csv.DictReader(open('heads.csv')) if r['obsid'].startswith('1046711')];o=[];sp={}
    for h in H:
        d=np.hypot((ga[:,0]-float(h['ra']))*np.cos(.288),ga[:,1]-float(h['dec']))*3600;j=d.argmin()
        if d[j]>2.5 or not G[j]['radial_velocity'] or float(h['snrr'])<30:continue
        l,f,v,m=rd(h['obsid']);sp[h['obsid']]=(l,norm(f,v));o.append((h,G[j]))
    print('plate stars with a Gaia speed',len(o));ids=[h['obsid'] for h,_ in o];R=[]
    for h,g in o:
        r=[float(g['radial_velocity']),float(g['radial_velocity_error']),float(g['teff'] or 0),float(h['z'])*C,float(h['snrr'])]
        for a in('blue','red','infrared','mg'):r+=shift(sp[h['obsid']],sp[T],*ARM[a])
        R.append([h['obsid'],h['fiber'],g['source_id'],g['phot_g_mean_mag']]+r)
    w=csv.writer(open('plate.csv','w'));w.writerow('obsid,fiber,gaia,g,gaia_v,gaia_e,teff,pipe_v,snrr,blue,blue_c,red,red_c,ir,ir_c,mg,mg_c'.split(','));w.writerows([[x if isinstance(x,str) else round(x,3) for x in r] for r in R])
    A=np.array([[float(x) for x in r[4:]] for r in R]);me=np.array([r[0]==T for r in R]);print('target row',np.round(A[me],2))
    q=~me&(A[:,1]<3)&(A[:,2]>3800)&(A[:,2]<5200);s=lambda x:(np.median(x),1.4826*np.median(abs(x-np.median(x))),len(x));print('pipeline minus Gaia, cool stars: median %.1f scatter %.1f n %d'%s((A[:,3]-A[:,0])[q]))
    for n,c in(('blue',5),('red',7),('ir',9),('mg',11)):
        k=q&(A[:,c+1]>.6);x=-(A[k,c]-A[k,0]);print(n,'target speed from each plate star: median %.1f scatter %.1f n %d -> error %.1f'%(*s(x),s(x)[1]*1.25/max(k.sum(),1)**.5))
