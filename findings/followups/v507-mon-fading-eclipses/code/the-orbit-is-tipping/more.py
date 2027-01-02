"""Rise and fall between eclipses; eclipse times sector by sector; depth seen from the ground and by Gaia against the tilt from TESS."""
import csv
from tilt import *
import tilt
def wave():
    for l,m in(('tilt',0),('light',0)):
        p=RR[(l,m,.3,0)];k=4;o=[]
        for j,d in enumerate(data(0)):
            inc,lt=(p[7+j],p[11]) if l=='tilt' else (p[11],p[7+j]);a=p[3+j]/1e3;f=np.interp((d['x']-a+.5)%1-.5,GR,curve(*p[:3],inc,.3,d['dt']));f=np.bincount(d['b'],f,NBN)/np.maximum(d['n'],1);f=f*(1-lt)+lt;X=2*np.pi*(d['X']-a);B=np.c_[np.ones(NBN),np.cos(X),np.sin(X),np.cos(2*X),np.sin(2*X)]*f[:,None];w=np.sqrt(d['n']);c=np.linalg.lstsq(B*w[:,None],d['Y']*w,rcond=None)[0];o.append((100*np.hypot(c[1],c[2])/c[0],100*np.hypot(c[1],c[2])/c[0]/(1-lt)))
        print('rise and fall once per orbit, percent:','as seen',[round(x[0],2) for x in o],'| own size if the cause is',l,[round(x[1],2) for x in o])
def mid(t,y,dt,prt=True):
    """main eclipse centre: smooth dip, as in the entry, plus a free slope and curve; each eclipse apart"""
    E=np.round((t-1204.72704)/1.0790220);h=(t-1204.72704-E*1.0790220)*24;o=[]
    def res(p,h,y):return y-(p[0]*(1+p[1]*h/5+p[2]*(h/5)**2)-p[3]*np.clip(1-((h-p[4])/p[5])**2,0,1)**1.5)
    k=abs(h)<4;r=least_squares(lambda p:res(p,h[k],y[k]),[np.median(y),0,0,.08,0,1.2],loss='soft_l1',f_scale=.006,bounds=([0,-1,-1,0,-1,.5],[9,1,1,.5,1,2.]));e=np.unique(E[k]);rng=np.random.default_rng(0);B=[]
    for _ in range(40):
        s=rng.choice(e,len(e));H=np.concatenate([h[k&(E==x)] for x in s]);Y=np.concatenate([y[k&(E==x)] for x in s]);B.append(least_squares(lambda p:res(p,H,Y),r.x,loss='soft_l1',f_scale=.006).x)
    return r.x[4]*60,np.std(B,0)[4]*60,100*r.x[3],100*np.std(B,0)[3],2*r.x[5],2*np.std(B,0)[5]
if __name__=='__main__':
    R=pickle.load(open('tilt.pkl','rb'));RR={(a[0],a[1],a[2],a[3]):p for a,c,p in R};wave()
    for s in(6,33,87,111):
        x=[x for x in LC if x[0]==s and x[1]==0][0];a=[x for x in LC if x[0]==s and x[1]==1.8][0];q=[(float(r['mjd_tdb_barycentric'])-56999.5,float(r['target'])) for r in csv.DictReader(open('entry/tess_light_curves.csv')) if r['sector']==str(s)];q=np.array(q);q[:,1]/=np.median(q[:,1]);j=abs(x[2][:,None]-q[:,0][None,:60]).min(0) if s in(6,33) else [0]
        for l,(t,y) in dict(own=(x[2],x[4]),aperture=(a[2],a[4]),entry=(q[:,0],q[:,1])).items():print('sector %3d %-8s centre %+.2f +- %.2f min, depth %.2f +- %.2f %%, length %.2f +- %.2f h'%(s,l,*mid(t,y,x[6])))
        if s in(6,33):print('   time stamps against the entry: %.1f s'%(np.median(j)*86400))
    Y=lambda t:2018.0+(t-1119.5)/365.25;tm=np.array([1479.3,2214.7,3677.0,4380.7])
    DS=list(csv.DictReader(open('entry/depth_per_season.csv')));print(DS[0])
    for key in(('tilt',0,.3,0),('tilt',1,.3,0),('tilt',1,.15,0),('tilt',1,.5,0),('both',0,.3,0)):
        p=RR[key];i=p[7:11];l=p[11] if key[0]=='tilt' else p[11:15].mean();k=np.polyfit(Y(tm)-2022,i,1);lim=np.degrees(np.arccos(p[0]+p[1]));f=lambda y:100*(1-l)*(1-curve(*p[:3],np.polyval(k,y-2022),key[2],1e-6).min())
        print(key,'rate %.3f deg/yr, scatter %.2f, tilt 2022 %.1f; eclipses end at %.1f deg, year %.0f; main eclipse in 2014.9: %.1f %%, 2016.9 %.1f, 2018.9 %.1f, 2022.9 %.1f, 2025.9 %.1f'%(k[0],(i-np.polyval(k,Y(tm)-2022)).std(),k[1],lim,2022+(lim-k[1])/k[0],*[f(y) for y in(2014.9,2016.9,2018.9,2022.9,2025.9)]))
