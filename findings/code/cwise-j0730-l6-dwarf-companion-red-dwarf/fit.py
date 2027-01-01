"""motion of a dwarf from every dated position tied to Gaia DR4 neighbours, with the parallax of the star; against the star's motion"""
import sys,json,csv,io,numpy as np; sys.path[:0]=['run','lib','wdl']; names=sys.argv[1:]; sys.argv=['x','1','1']
from viz import viz; from aip_tap import aq; from nsc import tap; from astropy.time import Time; from astropy.coordinates import get_body_barycentric
f=lambda x,k:float(x[k]) if x.get(k) not in(None,'') else np.nan; yr=lambda m:2000+(m-51544.5)/365.25; M=json.load(open('byw/m.json')); out=[]
def pf(t,ra,de):
    a,d=np.radians(ra),np.radians(de); e=get_body_barycentric('earth',Time(t,format='jyear',scale='tdb')).xyz.to('au').value; return np.array([e[0]*np.sin(a)-e[1]*np.cos(a),e[0]*np.cos(a)*np.sin(d)+e[1]*np.sin(a)*np.sin(d)-e[2]*np.cos(d)])
for n in names:
    x=[q for q in M if q['n'].startswith(n)][0]; ra,de=x['ra'],x['dec']; c=np.cos(np.radians(de)); W=.12; plx=1000/x['d']; E=[]
    g=aq(f"SELECT source_id,ra,dec,pmra,pmdec FROM gaiadr4.gaia_source WHERE ra>{ra-W/c} AND ra<{ra+W/c} AND dec>{de-W} AND dec<{de+W} AND phot_g_mean_mag<20 AND pmra_error<0.6"); G=np.array([[float(q[k]) for k in('ra','dec','pmra','pmdec')] for q in g]); px0=x['pmh']
    def tie(V,a,d,t):
        X=[]
        for q in V:
            if f(q,a)!=f(q,a): continue
            D=np.c_[(f(q,a)-G[:,0])*c*3.6e6-G[:,2]*(t-2017.5),(f(q,d)-G[:,1])*3.6e6-G[:,3]*(t-2017.5)]; i=np.argmin(np.hypot(*D.T))
            if np.hypot(*D[i])<600: X.append(D[i])
        return (np.median(X,0),len(X)) if len(X)>8 else (np.zeros(2),0)
    for cat,a,d,nm in(('II/246/out','RAJ2000','DEJ2000','2MASS'),('II/349/ps1','RAJ2000','DEJ2000','PS1'),('II/365/catwise','RA_ICRS','DE_ICRS','CatWISE'),('II/367/vhs_dr5','RAJ2000','DEJ2000','VISTA')):
        for k in range(3):
            try: V=[y for v in viz(cat,f"&-c={ra:.6f}{de:+.6f}&-c.rm=3",40000).values() for y in v]; break
            except Exception as e: V=[]
        for y in V:
            if nm=='2MASS': p=y['Date'].split('-'); t=int(p[0])+(int(p[1])-1+int(p[2])/30)/12; s=170
            elif nm=='PS1': t=yr(f(y,'Epoch')); s=max(30,1000*np.hypot(f(y,'e_RAJ2000'),.015))
            elif nm=='CatWISE': t=yr(f(y,'MJD')); s=np.hypot(1000*f(y,'e_RA_ICRS'),30)
            else: t=yr(np.nanmean([f(y,k) for k in('JMJD','HMJD','KsMJD')])); s=max(45,500*(f(y,'e_Jap3') if f(y,'e_Jap3')==f(y,'e_Jap3') else .2))
            dx,dy=(f(y,a)-ra)*c*3.6e6,(f(y,d)-de)*3.6e6; ex=np.array(px0)*(t-2015.4)
            if np.hypot(dx-ex[0],dy-ex[1])<900:
                o,m=tie(V,a,d,t); E.append((t,dx-o[0],dy-o[1],s,nm,m))
    w=.0006
    for k in range(2):
        s=tap(f"select ra,dec,raerr,decerr,mjd,filter,mag_auto from nsc_dr2.meas where ra between {ra-w/c} and {ra+w/c} and dec between {de-w} and {de+w}")
        if not s.startswith('ERR'): break
    else: print('NSC failed',n)
    if not s.startswith('ERR'):
        for y in csv.DictReader(io.StringIO(s)):
            t=yr(float(y['mjd'])); dx,dy=(float(y['ra'])-ra)*c*3.6e6,(float(y['dec'])-de)*3.6e6; ex=np.array(px0)*(t-2015.4)
            if np.hypot(dx-ex[0],dy-ex[1])<900: E.append((t,dx,dy,np.hypot(30,1300*float(y['raerr'])),'DECam '+y['filter'],0))
    T=np.array([e[0] for e in E])-2015; s=np.array([e[3] for e in E]); F=np.array([pf(e[0],ra,de) for e in E]); K=np.ones(len(E),bool)
    for it in range(4):
        R=[]
        for j in(0,1):
            z=np.array([e[1+j] for e in E])-plx*F[:,j]; A=np.c_[np.ones(len(T)),T]/s[:,None]; C=np.linalg.inv(A[K].T@A[K]); b=C@A[K].T@((z/s)[K]); R.append((b,C[1,1]**.5,(z-A@b*s)/s))
        K2=np.hypot(R[0][2],R[1][2])<4
        if (K2==K).all(): break
        K=K2
    ch=[(r[2][K]**2).sum()/max(1,K.sum()-2) for r in R]; e=R[0][1]*max(1,np.sqrt(np.mean(ch))); p=(R[0][0][1],R[1][0][1]); dd=np.hypot(p[0]-px0[0],p[1]-px0[1])
    print(f"{n} {x['t']} host {x['host']} d{x['d']} sep{x['sep']} au{x['au']} | dwarf ({p[0]:.1f},{p[1]:.1f})±{e:.1f} star {px0} | diff {dd:.1f} = {dd/e:.2f} sigma, fixed {np.hypot(*p)/e:.1f} | n {K.sum()}/{len(E)} chi2r {ch[0]:.1f} {ch[1]:.1f}")
    for q,k in sorted(zip(E,K)): print('   ',round(q[0],2),q[4],round(q[1]),round(q[2]),round(q[3]),q[5],'' if k else 'OUT')
    out.append(dict(n=x['n'],pm=p,e=e,E=[(q,bool(k)) for q,k in zip(E,K)],x=x,b=[r[0].tolist() for r in R]))
json.dump(out,open(f'byw/fit_{names[0]}.json','w'),default=float)
