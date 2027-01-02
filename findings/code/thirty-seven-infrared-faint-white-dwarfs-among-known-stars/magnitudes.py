import json,sys,math,csv,io,time,urllib.request,urllib.parse; sys.path[:0]=['run']; from viz import viz
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
S=json.load(open('irg/b.json')); print(len(S),flush=True)
def at(r,ep): dt=2017.5-ep; d=F(r,'dec')-dt*F(r,'pmdec')/3.6e6; return F(r,'ra')-dt*F(r,'pmra')/3.6e6/math.cos(math.radians(d)),d
def dl(q):
    for k in range(4):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen('https://datalab.noirlab.edu/tap/sync',urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode(),timeout=90).read().decode())))
        except Exception as e: er=e; time.sleep(2)
    return [{'ERR':repr(er)[:120]}]
def nsc(r):
    a,d=at(r,2016); rad=max(.9,F(r,'pm')*.002+.5)/3600
    return dl(f"select ra,dec,gmag,gerr,rmag,rerr,imag,ierr,zmag,zerr,ndet,mjd from nsc_dr2.object where 't'=q3c_radial_query(ra,dec,{a},{d},{rad})")
def delve(r):
    a,d=at(r,2017); return dl(f"select ra,dec,mag_psf_g,magerr_psf_g,mag_psf_r,magerr_psf_r,mag_psf_i,magerr_psf_i,mag_psf_z,magerr_psf_z from delve_dr2.objects where 't'=q3c_radial_query(ra,dec,{a},{d},{max(.9,F(r,'pm')*.002+.5)/3600})")
def ps(r):
    if F(r,'dec')<-30.5: return []
    a,d=at(r,2012)
    try: return [x for v in viz('II/349/ps1',f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+f"&-c.rs={max(1,F(r,'pm')*.0015+.7):.1f}",4).values() for x in v]
    except Exception as e: return [{'ERR':repr(e)[:80]}]
for n,f,w in (('ps1',ps,8),):
    with T(w) as ex:
        for r,v in zip(S,ex.map(f,S)): r[n]=v
    print(n,sum(bool(r[n]) for r in S),'err',sum(bool(r[n]) and 'ERR' in r[n][0] for r in S),next((r[n][0] for r in S if r[n] and 'ERR' in r[n][0]),''),flush=True); json.dump(S,open('irg/b.json','w'))
