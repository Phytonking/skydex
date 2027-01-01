"""dated positions of the T9 in Hubble and Euclid images, all on the frame of background galaxies in the Euclid VIS image (tied to Gaia DR4)"""
import sys,json,warnings,numpy as np,sep; warnings.filterwarnings('ignore'); sys.path[:0]=['lib']
from astropy.io import fits; from astropy.wcs import WCS; from scipy.spatial import cKDTree; from aip_tap import aq
from astropy.time import Time; from astropy.coordinates import get_body_barycentric
ra0,de0=61.1808,-64.3419; c0=np.cos(np.radians(de0)); yr=lambda m:2000+(m-51544.5)/365.25
def tan(a,d):  # gnomonic offsets, arcsec
    a,d,A,D=np.radians(a),np.radians(d),np.radians(ra0),np.radians(de0); q=np.sin(D)*np.sin(d)+np.cos(D)*np.cos(d)*np.cos(a-A)
    return np.c_[np.cos(d)*np.sin(a-A)/q,(np.cos(D)*np.sin(d)-np.sin(D)*np.cos(d)*np.cos(a-A))/q]*206264.806
def cat(f,sig,thr=4):
    h=fits.open(f); e=1 if len(h)>1 and h[0].data is None else 0; d=h[e].data.astype('f4').copy(order='C'); d=d.byteswap().newbyteorder() if d.dtype.byteorder=='>' else d; bad=~np.isfinite(d)|(d==0); d[bad]=0; d=np.ascontiguousarray(d)
    b=sep.Background(d,mask=bad,bw=64,bh=64); d=d-b.back(); o=sep.extract(d,thr,err=b.globalrms,mask=bad,minarea=4); w=WCS(h[e].header); px=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
    x,y,fl=sep.winpos(d,o['x'],o['y'],np.full(len(o),sig/px)); fx,fe,_=sep.sum_circle(d,x,y,2.5*sig/px,err=b.globalrms); r,_=sep.flux_radius(d,o['x'],o['y'],np.full(len(o),6.*max(1,sig/px)),.5); a,de=w.all_pix2world(x,y,0)
    k=(fx/fe>8)&(r*px<.9); print(f.split('/')[-1],'px %.3f'%px,'n',len(o),'used',k.sum()); return tan(a,de)[k],(fx/fe)[k],(r*px)[k]
V,vs,vr=cat('t9/euc_VIS_102008209.fits',.09)
G=aq(f"select ra,dec,pmra,pmdec,parallax,phot_g_mean_mag from gaiadr4.gaia_source where ra>{ra0-.065} and ra<{ra0+.065} and dec>{de0-.028} and dec<{de0+.028} and pmra_error<0.5"); g=np.array([[float(r[k]) for k in('ra','dec','pmra','pmdec','parallax','phot_g_mean_mag')] for r in G]); tE=yr(60479.05)
def pf(t,ra=ra0,de=de0):
    a,d=np.radians(ra),np.radians(de); e=get_body_barycentric('earth',Time(t,format='jyear',scale='tdb')).xyz.to('au').value; return np.array([e[0]*np.sin(a)-e[1]*np.cos(a),e[0]*np.cos(a)*np.sin(d)+e[1]*np.sin(a)*np.sin(d)-e[2]*np.cos(d)])
def gpos(t): F=pf(t); return tan(g[:,0],g[:,1])+((t-2017.5)*g[:,2:4]+np.outer(g[:,4],F))/1e3
def match(A,B,r): d,i=cKDTree(B).query(A); k=d<r; return np.nonzero(k)[0],i[k]
i,j=match(gpos(tE),V,.5); D=V[j]-gpos(tE)[i]; m=np.median(D,0); k=np.hypot(*(D-m).T)<.06; off=D[k].mean(0); print('VIS - Gaia: stars',k.sum(),'offset mas',(off*1e3).round(1),'scatter',(D[k].std(0)*1e3).round(1)); V=V-off
gs=gpos(tE)
def tie(P,sn,name,rmax=45,gal=True):
    """move P onto the VIS frame using sources that are not Gaia stars with notable motion"""
    # first guess by voting
    d,ii=cKDTree(V).query(P,k=12,distance_upper_bound=3.5); S=[(V[ii[q,r]]-P[q]) for q in range(len(P)) for r in range(12) if np.isfinite(d[q,r])]; S=np.array(S); n=[len(z) for z in cKDTree(S).query_ball_point(S,.12)]; s0=np.median(S[cKDTree(S).query_ball_point(S[np.argmax(n)],.12)],0)
    Q=P+s0; mv=np.hypot(g[:,2],g[:,3])>3; C=None
    for it in range(8):
        a,b=match(Q,V,.25 if it<2 else .12); near=cKDTree(gs[mv]).query(V[b])[0]>.6; a,b=a[near],b[near]; u=np.hypot(*P[a].T)<rmax+20; a,b=a[u],b[u]
        M=np.c_[np.ones(len(a)),P[a]]; w=1/np.hypot(.004,.25/np.minimum(sn[a],400)*.5+.003); kk=np.ones(len(a),bool)
        for z in range(6):
            C=np.linalg.lstsq(M[kk]*w[kk,None],V[b][kk]*w[kk,None],rcond=None)[0]; R=V[b]-M@C; q=np.hypot(*R.T)*w; s=1.48*np.median(q[kk]); kk=q<3*s
        Q=np.c_[np.ones(len(P)),P]@C
    rs=R[kk]; W=w[kk]**2; rms=np.sqrt((rs**2*W[:,None]).sum(0)/W.sum()); N=W.sum()**2/(W**2).sum(); print('   ',name,'shift',s0.round(2),'galaxies',kk.sum(),'weighted rms mas',(rms*1e3).round(0),'frame error at centre ~',(rms*1e3/np.sqrt(N/1)).round(1)); return Q,rms/np.sqrt(N)
out=[]
for f,t,sg in(('ic6f07010',yr(56330.48),.10),('ic6f09010',yr(56391.13),.10),('ic6f08010',yr(56391.05),.10),('idl211010',yr(58354.9),.10),('idl211020',yr(58354.96),.10),('euc_NIR-Y_102008209',tE,.2),('euc_NIR-J_102008209',tE,.2),('euc_NIR-H_102008209',tE,.2)):
    P,sn,r=cat(f't9/{f}.fits',sg); Q,fe=tie(P,sn,f); ex=np.array([.0,0])+np.array([-.039,-.050])*(t-tE)+.0; q=np.hypot(*(Q-ex).T); k=np.argsort(q)[:3]
    for z in k: print('      near',Q[z].round(3),'from expected',q[z].round(2),'S/N',sn[z].round(0),'r50',r[z].round(2))
    z=[z for z in k if q[z]<.6]
    if z: z=z[0]; out.append(dict(f=f,t=float(t),x=float(Q[z][0]),y=float(Q[z][1]),sn=float(sn[z]),fe=[float(v) for v in fe],r=float(r[z])))
    # check on Gaia stars: are they where Gaia DR4 says?
    a,b=match(gpos(t),Q,.3); d=(Q[b]-gpos(t)[a])*1e3; kk=(g[a,5]>16)&(g[a,5]<20.7); print('      Gaia stars here minus Gaia prediction, mas:',d[kk].round(0).tolist()[:12])
json.dump(out,open('t9/pos.json','w'))
