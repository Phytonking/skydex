"""Chart data: depth of the main eclipse by survey, and the line predicted by the tilt from TESS alone. Also the end of the eclipses for four star models."""
from seasons import *
k=np.polyfit(tm-2022,R[KEY][11:19],1);z=np.arange(1976,2044.1,1.);open('c_line.csv','w').write('y,d\n'+''.join('%.1f,%.2f\n'%(y,dep(np.polyval(k,y-2022))) for y in z))
for s,n in(('ASAS-SN','asas'),('WISE','wise')):open(f'c_{n}.csv','w').write('y,d\n'+''.join('%.2f,%.1f\n'%(x[2],x[3]) for x in D_ if x[0]==s and x[1]=='main'))
open('c_plates.csv','w').write('y,d\n'+''.join('%.2f,%.1f\n'%(x[2],x[3]) for x in D_ if 'plates' in x[0] and x[0]!='all plates'))
T=list(csv.DictReader(open('entry/depth_per_season.csv')));print('fit to TESS, main eclipse %:',dep(R[KEY][11:19]).round(1),'entry',[r['light_lost_percent'] for r in T if r['survey']=='TESS' and r['eclipse']=='main'])
for key,p in R.items():
    if key[0]!='tilt':continue
    k=np.polyfit(tm-2022,p[11:19],1);g=np.degrees(np.arccos(p[0]+p[1]));print(key,'rate %.3f, tilt late 2019 %.2f, late 2024 %.2f, 90 deg in %.0f, last eclipses %.0f'%(k[0],*np.polyval(k,np.array([-2.25,2.75])),2022+(90-k[1])/k[0],2022+(g-k[1])/k[0]))
# eclipse length, half depth, straight from the folded light curves
LCs=LC
for x in LC:
    if x[1]==0:
        s,_,t,ph,y,sd,dt,T_=x;h=((ph+.5)%1-.5)*3.693602*24;b=np.arange(-4,4.01,.25);m=np.array([np.median(y[abs(h-q)<.15]) if (abs(h-q)<.15).sum()>2 else np.nan for q in b]);print('sector',s,'hours below 98 percent of full light: %.2f'%(.01*(np.interp(np.arange(-4,4,.01),b[np.isfinite(m)],m[np.isfinite(m)])<.98).sum()),'step %d s'%(dt*86400))
