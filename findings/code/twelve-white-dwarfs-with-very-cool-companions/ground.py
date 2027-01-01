import json,sys,csv,io,urllib.parse,urllib.request,time,numpy as np; sys.path[:0]=['lib','run']
from viz import viz; from concurrent.futures import ThreadPoolExecutor as TP
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
def tap(q):
    for k in range(2):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('https://datalab.noirlab.edu/tap/sync',urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode(),timeout=100).read().decode())))
        except Exception as e: err=repr(e)[:80]; time.sleep(3)
    return [{'ERR':err}]
bravo=set('1556005701461744640 4134318824595398656 2250878530315964800 1047912479093335040 4977418740133758592 5037650983536025728 1321738565728168448 3706548701910085760 4712727980220151424 5871887083021078400 5863122429179888000 1944297786138721280'.split())|{'3683519503881169920','5003798566704875136','357479272034582528','3466916670990633088','3669594223474706048'}
X=[x for x in json.load(open('wd5/nov.json')) if x['w']['source_id'] not in bravo]; json.dump(X,open('wd5/c17.json','w'),default=str)
T={'ls_dr10.tractor':'ra,dec,type,dered_mag_g,dered_mag_r,dered_mag_i,dered_mag_z,snr_z,ref_id','nsc_dr2.object':'ra,dec,gmag,rmag,imag,zmag,ymag,pmra,pmraerr,pmdec,pmdecerr,ndet,mjd','des_dr2.main':'ra,dec,mag_auto_g,mag_auto_r,mag_auto_i,mag_auto_z,mag_auto_y'}
V={'II/349/ps1':(-5,('gmag','rmag','imag','zmag','ymag')),'II/367/vhs_dr5':(-5.5,('Yap3','Jap3','Hap3','Ksap3')),'II/246/out':(-17.5,('Jmag','e_Jmag','Hmag','Kmag','Qflg')),'II/365/catwise':(-2.5,('W1mproPM','W2mproPM','pmRA','pmDE')),'II/319/las9':(-9,('Ymag','Jmag1','Hmag','Kmag'))}
def one(x):
    w,d=x['w'],x['o']; o=[f"## {w['source_id']} + {d['source_id']} {x['sep']:.2f}\" pmW ({F(w,'pmra'):.1f},{F(w,'pmdec'):.1f}) pmU ({F(d,'pmra'):.1f}±{F(d,'pmra_error'):.1f},{F(d,'pmdec'):.1f}±{F(d,'pmdec_error'):.1f}) plx {F(w,'parallax'):.2f}±{F(w,'parallax_error'):.2f} / {F(d,'parallax'):.2f}±{F(d,'parallax_error'):.2f} UCD G{F(d,'phot_g_mean_mag'):.2f} RP{F(d,'phot_rp_mean_mag'):.2f} ruwe{F(d,'ruwe'):.2f} vis{d['visibility_periods_used']} aen{F(d,'astrometric_excess_noise'):.2f} mp{d['ipd_frac_multi_peak']} | WD BP{F(w,'phot_bp_mean_mag'):.2f} G{F(w,'phot_g_mean_mag'):.2f} RP{F(w,'phot_rp_mean_mag'):.2f} ruwe{F(w,'ruwe'):.2f}"]
    for n,s in(('W',w),('U',d)):
        a,de=F(s,'ra'),F(s,'dec'); c=np.cos(np.radians(de)); r_=2.5/3600
        for t,cols in T.items():
            for r in tap(f"select {cols} from {t} where ra between {a-r_/c} and {a+r_/c} and dec between {de-r_} and {de+r_}"):
                if 'ERR' in r: o.append(f'   {n} {t} {r}'); continue
                q=np.hypot((F(r,'ra')-a)*c,F(r,'dec')-de)*3600
                if q<1.5: o.append(f"   {n} {t} d={q:.2f}\" "+str({k:v[:6] for k,v in r.items() if v and k not in('ra','dec')}))
        for t,(dt,cols) in V.items():
            A=a+dt*F(s,'pmra')/3.6e6/c; D=de+dt*F(s,'pmdec')/3.6e6
            try:
                for tt,v in viz(t,f'&-c={A}+{D}&-c.rs=1.3&-out.add=_r',10).items():
                    for r in v: o.append(f"   {n} {t} d={r.get('_r')}\" "+str({k:r[k] for k in cols if r.get(k)}))
            except Exception as e: o.append(f'   {n} {t} ERR')
    return o
with TP(5) as ex:
    for o in ex.map(one,X): print('\n'.join(o),flush=True)
