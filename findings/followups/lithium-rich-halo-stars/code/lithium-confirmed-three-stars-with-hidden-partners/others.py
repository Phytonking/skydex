"""Other elements with the same correction: expected strength from each star's calcium, iron, magnesium, hydrogen lines and temperature; twins show the scatter. Barium, strontium and carbon would be strong if an old giant partner had fed the star."""
import csv,numpy as np
R=list(csv.DictReader(open('lines.csv')));P={(r['li_star'],r['gaia']):r for r in csv.DictReader(open('pick.csv'))};S={r['gaia_dr3']:r for r in csv.DictReader(open('entry/stars.csv'))}
R=[r for r in R if not S[r['li_star']]['note'].startswith('unclear')];L=np.array([r['gaia']==r['li_star'] for r in R]);f=lambda k:np.array([float(r[k] or 'nan') for r in R]);v=abs(f('vrad'));p=lambda k:np.array([float(P[(r['li_star'],r['gaia'])][k]) for r in R])
Xa=np.c_[p('teff'),p('logg'),f('Ca II'),f('Fe I'),f('Mg b'),f('H alpha')];ok0=np.isfinite(Xa).all(1);rng=np.random.default_rng(2);out=[]
print('lithium stars',L.sum())
for k in('Ba II','Sr II','CH','K I','O I 7774','Ca I','fake1','fake5','fake8','fake12'):
    y=f(k);g=ok0&np.isfinite(y)&((v>60)|(k!='K I'));c0=np.median(Xa[g],0);X=(Xa-c0)/(1.4826*np.median(abs(Xa[g]-c0),0));g=g&(abs(X)<5).all(1);X=np.clip(X,-5,5);X=np.c_[np.ones(len(X)),X,X**2];tw=g&~L;ok=tw.copy()
    for _ in range(4):b=np.linalg.lstsq(X[ok],y[ok],rcond=None)[0];r=y-X@b;s=1.4826*np.median(abs(r[ok]));ok=tw&(abs(r)<4*s)
    d=r[g&L];nu=np.array([np.median(rng.choice(r[tw],len(d),replace=False)) for _ in range(8000)]);hi=(d>3*s).sum();ht=(r[tw]>3*s).mean();print(f'{k:9s} twins have {np.median(y[tw]):.0f} mA | lithium stars {np.median(d):+.0f} +- {nu.std():.0f} | single stars above 3 x scatter ({s:.0f}): {hi}/{len(d)}, twins {100*ht:.1f}%',[R[i]['gaia'] for i in np.flatnonzero(g&L) if r[i]>3*s][:6]);out.append([k,round(np.median(y[tw])),round(np.median(d)),round(nu.std()),hi,len(d),round(100*ht,1)])
    if k in('Ba II','CH'):   # does the test see stars that are rich in these?  how much stronger is the line in a star with 3 x more iron
        q=tw;c=np.polyfit(p('feh')[q],y[q],1);print('      %s grows by %.0f mA for 1 dex more metals'%(k,c[0]))
w=csv.writer(open('others.csv','w'));w.writerow('line,twins_mA,difference,error,strong_stars,stars,twins_strong_percent'.split(','));w.writerows(out)
