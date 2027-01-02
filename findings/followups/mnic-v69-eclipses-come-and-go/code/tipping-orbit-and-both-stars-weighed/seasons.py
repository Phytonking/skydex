"""Older and ground depths (table of the entry) against the tilt fitted to TESS alone; then one swing to and fro for the whole century."""
import csv
from tilt import *
R={(a[0],a[1],a[2],a[3]):p for a,c,p in pickle.load(open('tilt.pkl','rb'))};Y=lambda t:2018.0+(t-1119.5)/365.25;tm=Y(np.array([x['t'] for x in data(0)]))
D_=[(r['survey'],r['eclipse'],float(r['mean_year']),float(r['light_lost_percent']),100*.921*float(r['error'])*10**(-.4*float(r['depth_mag']))) for r in csv.DictReader(open('entry/depth_per_season.csv')) if r['error']]
IG=np.linspace(70,90,201)
def table(key):
    """percent of light lost against tilt, both eclipses"""
    p=R[key];o=[]
    for i in IG:f=curve(*p[:3],i,key[2],1e-6);n=abs(GR)<.25;o.append((1-f[n].min(),1-f[~n].min()))
    return 100*(1-p[19])*np.array(o)
KEY=('tilt',0,.3,0);TAB=table(KEY);dep=lambda i,e='main':np.interp(90-abs(90-i),IG,TAB[:,0 if e=='main' else 1])
if __name__=='__main__':
    for key in(KEY,('tilt',1,.3,0),('tilt',1,.5,0)):
        T=table(key);p=R[key];k=np.polyfit(tm-2022,p[11:19],1);k2=np.polyfit(tm-2022,p[11:19],2);dp=lambda y,e:np.interp(90-abs(90-np.polyval(k,y-2022)),IG,T[:,0 if e=='main' else 1])
        print(key,'rate %.3f deg/yr, scatter %.3f; bend %.4f; 90 deg in %.1f; grazing limit %.1f deg, reached %.0f'%(k[0],(p[11:19]-np.polyval(k,tm-2022)).std(),k2[0],2022+(90-k[1])/k[0],np.degrees(np.arccos(p[0]+p[1])),2022+(np.degrees(np.arccos(p[0]+p[1]))-k[1])/k[0]))
        for s in('ASAS-SN','WISE'):
            for e in('main','second'):
                q=np.array([x[2:] for x in D_ if x[0]==s and x[1]==e]);m=dp(q[:,0],e);w=1/q[:,2]**2;c=(w*m*q[:,1]).sum()/(w*m*m).sum();mu=(w*q[:,1]).sum()/w.sum();print('   %-8s %-6s %2d seasons | as predicted chi2 %.1f | one scale %.2f +- %.2f: %.1f | steady depth %.1f'%(s,e,len(q),(w*(q[:,1]-m)**2).sum(),c,(w*m*m).sum()**-.5,(w*(q[:,1]-c*m)**2).sum(),(w*(q[:,1]-mu)**2).sum()),'| before 2019.5: seen',[(round(a,1),round(b,1)) for a,b in q[q[:,0]<2019.5][:,1:]],'predicted',m[q[:,0]<2019.5].round(1))
        print('   straight line, main eclipse %:',' '.join('%d:%.1f'%(y,dp(y,'main')) for y in(1928,1937,1945,1961,1970,1975,1982,1990,1999,2010,2030,2035,2040,2045)))
    # a swing: i = m + b cos(2 pi (y-y0)/S)
    p=R[KEY];it=p[11:19];PL=[x for x in D_ if 'plates' in x[0] and x[0]!='all plates'];print([(x[0],x[2],round(x[3],1),round(x[4],1)) for x in PL]);AW=[x for x in D_ if x[0] in('ASAS-SN','WISE')]
    def era(y0,y1,f):return np.mean([f(y) for y in np.linspace(y0,y1,9)])
    SP={1929.1:(1925,1931.9),1937.:(1932,1939.9),1945.5:(1940,1954),1961.1:(1955,1965),1982.2:(1970,1989)}
    def cst(q,S,parts=False):
        m,b,y0=q;I=lambda y:m+b*np.cos(2*np.pi*(y-y0)/S);r=list((it-I(tm))/.08);r+=[(x[3]-dep(I(x[2]),x[1]))/np.hypot(x[4],1.5) for x in AW];r2=[(x[3]-era(*SP[x[2]],lambda y:dep(I(y))))/x[4] for x in PL];return (np.sum(np.square(r)),np.sum(np.square(r2)),[round(era(*SP[x[2]],lambda y:dep(I(y))),1) for x in PL]) if parts else np.r_[r,r2]
    print('swing period, chi2 modern + plates, middle tilt, half-swing, depths on plates, farthest tilt, end of eclipses');o=[]
    for S in(70,80,90,100,110,120,130,140,160,180,200,240,300):
        B=None
        for m in(70,76,80,84,88,92,96,100,104,110):
            for b in(6,12,20,30):
                for y0 in(2000,):
                    c_=np.clip((90-m)/b,-.95,.95);y=2010.5-S*np.arccos(c_)/2/np.pi
                    r=least_squares(cst,[m,b,y],args=(S,),max_nfev=60)
                    if B is None or r.cost<B.cost:B=r
        a=cst(B.x,S,True);I=lambda y:B.x[0]+B.x[1]*np.cos(2*np.pi*(y-B.x[2])/S);yy=np.arange(2026,2126,.25);z=[y for y in yy if dep(I(y))<.3];print(S,'%.1f + %.1f = %.1f'%(a[0],a[1],a[0]+a[1]),B.x.round(1),a[2],'range %.1f to %.1f'%(B.x[0]-abs(B.x[1]),B.x[0]+abs(B.x[1])),'none from',z[0] if z else 'never',flush=True)
