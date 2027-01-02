import numpy as np,json,math,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Z=np.load('irg/spec.npz'); S={r['source_id']:r for r in json.load(open('irg/f.json'))}
N={'J1515-0119':('4418212520726313472','DESI dark'),'J2258+0128':('2655449228235108224','DESI dark'),'J1135+1316':('3917909853636643712','SDSS'),'J1205+5235':('1548986036976879616','SDSS')}
def rb(w,f,iv,b):
    e=np.arange(3650,9850,b); k=np.digitize(w,e); o=[]
    for i in range(1,len(e)):
        m=(k==i)&(iv>0)
        if m.sum()>3: o.append((e[i-1]+b/2,np.sum(f[m]*iv[m])/iv[m].sum(),iv[m].sum()**-.5))
    return np.array(o).T
fig,ax=plt.subplots(4,1,figsize=(9,11),sharex=True); import csv; out=csv.writer(open('irg/spectra.csv','w')); out.writerow(['star','wavelength_a','flux_1e-17','error'])
for a,(n,(i,src)) in zip(ax,N.items()):
    ks=[k for k in Z.files if k.startswith(n+' '+src)]; w=np.concatenate([Z[k][0] for k in ks]); f=np.concatenate([Z[k][1] for k in ks]); v=np.concatenate([Z[k][2] for k in ks]); o=np.argsort(w); w,f,v=w[o],f[o],v[o]
    q=rb(w,f,v,20 if 'DESI' in src else 40); a.errorbar(q[0],q[1],q[2],lw=.9,color='#1c4e80',elinewidth=.4)
    for z in zip(*q): out.writerow([n,z[0],round(z[1],3),round(z[2],3)])
    for s,c in S[i]['c'].items():
        for b,l in (('g',4810),('r',6170),('i',7520),('z',8660)):
            if c[b]==c[b]: a.plot(l,10**(-.4*(c[b]+48.6))*2.998e18/l**2/1e-17,'o' if s=='PS1' else 's',color='#d6336c',ms=6)
    for l,t in ((6563,'H-alpha'),(4861,'H-beta'),(3934,'Ca'),(4737,'C2'),(5165,'C2'),(5892,'Na')): a.axvline(l,color='0.75',lw=.7); a.text(l,a.get_ylim()[1],t,fontsize=7,rotation=90,va='top')
    a.set_title(f'{n}  {src}',loc='left',fontsize=10); a.set_ylabel('flux'); m=np.median(q[1]); a.set_ylim(min(0,-.1*m),2.2*m)
    # line test: equivalent width of H-alpha in +-25 A against the local continuum
    for l,t,h in ((6563,'Ha',20),(4861,'Hb',20),(5892,'Na',15),(3934,'CaK',15),(5165,'C2',60)):
        c=((abs(w-l)>h+10)&(abs(w-l)<h+110)&(v>0)); g=(abs(w-l)<h)&(v>0)
        if c.sum()>20 and g.sum()>5:
            p=np.polyfit(w[c]-l,f[c],1,w=np.sqrt(v[c])); y=np.polyval(p,w[g]-l); dw=np.gradient(w[g]); print(n,t,f"EW {np.sum((1-f[g]/y)*dw):.1f} ± {np.sqrt(np.sum(dw**2/v[g]))/abs(np.median(y)):.1f} A")
plt.tight_layout(); plt.savefig('irg/spectra.png',dpi=85)
