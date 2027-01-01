"""Euclid NISP spectra (DR1 combined, IRSA HATS copy) of the candidates and of known dwarfs with published spectral types"""
import pickle,json,csv,sys,re,numpy as np,pyarrow.fs as fs,pyarrow.parquet as pq
from astropy_healpix import HEALPix; import astropy.units as u
from concurrent.futures import ThreadPoolExecutor as T
s=fs.S3FileSystem(anonymous=True,region='us-east-1',request_timeout=120); B='nasa-irsa-euclid-dr1/contributed/dr1/hats/reformatted_catalogs/sir_combined_spectra_v2/euclid_dr1_reformatted_catalogs_sir_combined_spectra_v2-hats'
tx=s.open_input_file(B+'/healpix9_to_partition.txt').read().decode(); ln=tx.splitlines(); print(ln[:3],len(ln))
M={}
for l in ln:
    q=re.findall(r'\d+',l)
    if len(q)>=4 and not l.startswith('#'): M[int(q[0])]=(int(q[1]),int(q[3]))
h9=HEALPix(nside=2**9,order='nested'); hx=HEALPix(nside=2**29,order='nested')
Q=[dict(k='cand',name=r['hosts'][0],ra=r['ra'],dec=r['dec'],t=r['status'],rad=.5) for r in json.load(open('bd/final.json'))]+[dict(k='cand',name=n,ra=a,dec=d,t='undecided',rad=.5) for n,a,d in(('4743494617668479232',31.05884,-55.18786),('2954612735698452608',79.43873,-28.46017),('4771200279172206464',78.33638,-52.79703))]
fl=lambda x:float(x) if x not in('','null','NaN',None) else np.nan
hd=None
for r in csv.DictReader(open('bd/ucs/main.csv')):
    a,d=fl(r['ra_j2000_formula']),fl(r['dec_j2000_formula']); pa,pd=fl(r.get('pmra_formula')),fl(r.get('pmdec_formula')); pa,pd=(0 if np.isnan(x) else x for x in(pa,pd)); c=np.cos(np.radians(d)); pass
    Q.append(dict(k='ucs',name=r['name'],ra=a+pa*24.7/3.6e6/c,dec=d+pd*24.7/3.6e6,t=(r.get('spt_opt'),r.get('spt_ir'),r.get('multiplesystem_unresolved_in_this_table')),rad=2.))
for l in open('bd/ucs/2611.35138/main.tex'):
    m=re.match(r'(E\d+) & (J\S+) & ([\d.]+) & (-?[\d.]+) & (\S+) &',l)
    if m: Q.append(dict(k='dom',name=m[1],ra=float(m[3]),dec=float(m[4]),t=m[5],rad=.5))
p9=h9.lonlat_to_healpix([q['ra'] for q in Q]*u.deg,[q['dec'] for q in Q]*u.deg); G={}
for q,p in zip(Q,p9):
    if int(p) in M and np.isfinite(q['ra']): G.setdefault(M[int(p)],[]).append(q)
print({k:sum(q['k']==k for v in G.values() for q in v) for k in('cand','ucs','dom')},len(G),'partitions',flush=True)
O=sorted(G.items(),key=lambda a:(-any(q['k']=='cand' for q in a[1]),-sum({'cand':0,'ucs':3,'dom':1}[q['k']] for q in a[1])))[:190]; G=dict(O)
def go(a):
    (o,n),L=a; out=[]
    try:
        f=f'{B}/dataset/Norder={o}/Dir={n//10000*10000}/Npix={n}/part0.snappy.parquet'; p=pq.ParquetFile(s.open_input_file(f,),pre_buffer=True); md=p.metadata
        for g in range(md.num_row_groups):
            x=md.row_group(g); S={x.column(i).path_in_schema:x.column(i).statistics for i in range(9)}; lo,hi=S['_healpix_29'].min,S['_healpix_29'].max; W=[]
            for q in L:
                off=np.array([[0,0],[1,0],[-1,0],[0,1],[0,-1]])*q['rad']/3600; hh=hx.lonlat_to_healpix((q['ra']+off[:,0]/np.cos(np.radians(q['dec'])))*u.deg,(q['dec']+off[:,1])*u.deg)
                if ((hh>=lo)&(hh<=hi)).any(): W.append(q)
            if not W: continue
            t=p.read_row_group(g,columns=['object_id','ra_obj','dec_obj','lrange','n_dith']); ra,de=t['ra_obj'].to_numpy(),t['dec_obj'].to_numpy(); I=[]
            for q in W:
                dd=np.hypot((ra-q['ra'])*np.cos(np.radians(q['dec'])),de-q['dec'])*3600
                I+=[(q,int(i),float(dd[i])) for i in np.nonzero(dd<q['rad'])[0]]
            if I:
                z=p.read_row_group(g,columns=['spectrum']).take([i for _,i,_ in I]).to_pylist()
                for (q,i,dd),y in zip(I,z): out.append(dict(q,oid=str(t['object_id'][i]),dist=dd,lr=str(t['lrange'][i]),nd=int(t['n_dith'][i].as_py()),sp=y['spectrum']))
    except Exception as e: print('ERR',o,n,repr(e)[:150],flush=True)
    return out
R=[]
with T(12) as ex:
    for j,o in enumerate(ex.map(go,G.items())):
        R+=o
        if j%20==0: print(j,len(R),flush=True); pickle.dump(R,open('bd/spectra.pkl','wb'))
import pickle; pickle.dump(R,open('bd/spectra.pkl','wb')); print('DONE',len(R),{k:len({r['name'] for r in R if r['k']==k}) for k in('cand','ucs','dom')})
