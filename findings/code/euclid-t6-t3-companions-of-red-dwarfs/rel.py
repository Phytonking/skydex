"""dwarf minus star in VISTA, DES and Euclid, each tied to Gaia with neighbouring stars; type and brightness check"""
import sys,json,csv,pickle,numpy as np; sys.path[:0]=['run','lib','bd']
from viz import viz; from aip_tap import aq; import typ,dates
f=lambda x,k:float(x[k]) if x.get(k) not in(None,'') else np.nan
H={r['source_id']:r for r in csv.DictReader(open('bd/host.csv'))}; SP=pickle.load(open('tdw/spectra.pkl','rb'))
for e,h,ra,dec in(('E53736191','4736523645228631936',53.7361913,-51.0728505),('E23725368','4909954665159764352',23.7253681,-56.6830792),('E69018063','4675351353745326080',69.0180638,-64.0828368)):
    c=np.cos(np.radians(dec)); hh=H[h]; pm=np.array([f(hh,'pmra'),f(hh,'pmdec')]); t0=np.mean([2000+(t-51544.5)/365.25 for _,t in dates.dates(ra,dec)]); print('\n##',e,'Euclid date',round(t0,3),'host pm',pm.round(1))
    g=np.array([[float(x[k]) for k in('ra','dec','pmra','pmdec')] for x in aq(f"SELECT source_id,ra,dec,pmra,pmdec FROM gaiadr4.gaia_source WHERE ra>{ra-.15/c} AND ra<{ra+.15/c} AND dec>{dec-.15} AND dec<{dec+.15} AND phot_g_mean_mag<20.5 AND pmra_error<1")])
    for cat,A,D in(('II/367/vhs_dr5','RAJ2000','DEJ2000'),('II/371/des_dr2','RA_ICRS','DE_ICRS')):
        V=[x for y in viz(cat,f"&-c={ra:.6f}{dec:+.6f}&-c.rm=8",30000).values() for x in y]; p=np.array([[f(x,A),f(x,D)] for x in V]); vhs='vhs' in cat
        near=[x for x in V if np.hypot((f(x,A)-ra)*c,f(x,D)-dec)*3600<3]
        for m in near:
            if vhs: tm=2000+(np.nanmean([f(m,k) for k in('JMJD','HMJD','KsMJD','YMJD')])-51544.5)/365.25
            else: tm=2016.3
            X=[]
            for a,d in p:
                r=np.c_[(a-g[:,0])*c*3.6e6-g[:,2]*(tm-2017.5),(d-g[:,1])*3.6e6-g[:,3]*(tm-2017.5)]; i=np.hypot(*r.T).argmin()
                if np.hypot(*r[i])<600: X.append(r[i])
            X=np.array(X); o=np.median(X,0); q=np.array([(f(m,A)-ra)*c*3.6e6,(f(m,D)-dec)*3.6e6])-o; w=q/(tm-t0); print(cat[3:6],round(tm,2),'offset',o.round(),len(X),'moved',(-q).round(),'motion',w.round(1),'expected shift',(pm*(t0-tm)).round(),'J',f(m,'Jap3'),f(m,'e_Jap3'),'z',f(m,'zmag'),'Y',f(m,'Ymag'))
    d=5*np.log10(f(hh,'parallax'))-10; print('dist mod',round(-d,2))
    for r in SP:
        if r['name']==e:
            F,E=typ.bn(r); s=dict(F=F,E=E); print('pix',np.isfinite(F).sum(),'snr',round(float(np.nanmedian(F/E)),1)); z=typ.fit(s,e)
            if z: print(typ.nm(z[0]),round(z[1],1),[(round(x[0],2),typ.nm(x[1]),x[2]) for x in z[2]])
