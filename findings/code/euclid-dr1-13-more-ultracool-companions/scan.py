import pyarrow.fs as fs, pyarrow.parquet as pq, time,json,os,csv,numpy as np
from scipy.spatial import cKDTree; from concurrent.futures import ThreadPoolExecutor as T, as_completed
s=fs.S3FileSystem(anonymous=True,region='us-east-1',request_timeout=60); B='nasa-irsa-euclid-dr1/contributed/dr1/hats/reformatted_catalogs/mer_catalogue_wide_survey/euclid_dr1_reformatted_catalogs_mer_catalogue_wide_survey-hats'
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
L=list(csv.DictReader(open('bd2/hostA.csv'))); nA=len(L); L+=[r for r in csv.DictReader(open('bd/host.csv')) if float(r['pmra'])**2+float(r['pmdec'])**2>3600]; f=lambda k:np.array([float(r[k]) for r in L]); d0=f('dec'); dt=2024.7-2017.5; A=f('ra')+f('pmra')*dt/3.6e6/np.cos(np.radians(d0)); D=d0+f('pmdec')*dt/3.6e6; plx=f('parallax'); isA=np.arange(len(L))<nA; rad=np.where(isA,10*plx,np.minimum(300,20*plx)); rin=np.where(isA,1,np.minimum(60,5*plx))
n=len(L); HA=np.r_[A,A+.2/np.cos(np.radians(D))]; HD=np.r_[D,D+.2]; HR=np.r_[rad,rad]; HI=np.r_[rin,rin]; P=V(HA,HD); K=cKDTree(P); print(n,'hosts + fakes',flush=True)
F=sorted(x.path for x in s.get_file_info(fs.FileSelector(B+'/dataset',recursive=True)) if 'Npix' in x.path and x.path.endswith('.parquet'))
C1=['ra','dec','flux_vis_psf','flux_j_templfit','flux_h_templfit','flux_y_templfit']; C2=['object_id','fluxerr_vis_psf','fluxerr_j_templfit','fluxerr_h_templfit','fluxerr_y_templfit','flux_j_2fwhm_aper','flux_y_2fwhm_aper','flux_h_2fwhm_aper','mumax_minus_mag','point_like_prob','spurious_prob','gaia_id','det_quality_flag','ellipticity','flux_z_ext_decam_templfit','flux_i_ext_decam_templfit']
def go(k):
    o=f'bd2/o/{k}.json'
    if os.path.exists(o): return 0
    p=pq.ParquetFile(s.open_input_file(F[k])); out=[]; cov=[]
    for g in range(p.metadata.num_row_groups):
        x=p.read_row_group(g,columns=C1); a,d,v,j,h,y=(x[c].to_numpy(zero_copy_only=False).astype(float) for c in C1); v0=np.where(np.isfinite(v)&(v>0),v,0)
        with np.errstate(all='ignore'): q=(j>23.9-0) if 0 else (j>9.1)&(v0*13.2<j)&(h<2.5*j)   # J<21.5, VIS-J>2.8, J-H<1
        i=np.nonzero(q)[0]
        if len(i):
            r,ho=K.query(V(a[i],d[i]),distance_upper_bound=np.radians(301/3600)); m=np.isfinite(r)
            if m.any():
                i=i[m]; z=p.read_row_group(g,columns=C2).take(i).to_pylist()
                for c,t in zip(z,i):
                    W=V(a[t:t+1],d[t:t+1])[0]; c={u:(str(w) if u in('object_id','gaia_id') else w) for u,w in c.items()}; c.update(ra=a[t],dec=d[t],v=v[t],j=j[t],h=h[t],y=y[t]); c['hosts']=[]
                    for q_ in K.query_ball_point(W,np.radians(301/3600)):
                        sep=np.degrees(np.linalg.norm(W-P[q_]))*3600
                        if HI[q_]<sep<HR[q_]: c['hosts'].append((L[q_%n]['source_id'],int(q_>=n),round(float(sep),2)))
                    if c['hosts']: out.append(c)
        # coverage: which real/fake hosts have any Euclid source within 20 arcsec
        t=cKDTree(V(a,d)); m0,m1=V(a,d).min(0)-2e-4,V(a,d).max(0)+2e-4; w=np.nonzero(((P>m0)&(P<m1)).all(1))[0]
        if len(w): dd=t.query(P[w],distance_upper_bound=np.radians(20/3600))[0]; cov+=w[np.isfinite(dd)].tolist()
    json.dump(dict(c=out,cov=[int(u) for u in cov]),open(o,'w'),default=float); return len(out)
t=time.time(); tot=0
with T(10) as ex:
    u={ex.submit(go,k):k for k in range(len(F))}
    for jn,x in enumerate(as_completed(u)):
        try: tot+=x.result()
        except Exception as e: print('bad',u[x],repr(e)[:160],flush=True)
        if jn%40==0: print(jn,tot,round(time.time()-t),flush=True)
print('DONE',tot,round(time.time()-t),flush=True)
