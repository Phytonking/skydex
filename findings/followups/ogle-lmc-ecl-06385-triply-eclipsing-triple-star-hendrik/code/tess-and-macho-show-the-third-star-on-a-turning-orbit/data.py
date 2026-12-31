"""All ground and Gaia light of 06385: time (JD-2450000), dimming (mag), noise, survey"""
import csv,numpy as np
PI,TI=6.47045,6002.54   # refitted here: eclipses at phase 0 and 0.51
def macho():
    o={'W':[],'E':[]}
    for l in open('d/macho_06385.txt'):
        q=l.split(';'); v=[]
        for j in (9,24):
            m,e=float(q[j]),float(q[j+1]); v+= [m,e] if m>-90 and 0<=e<.2 else [np.nan,np.nan]
        o[q[6]].append((float(q[4])-49999.5,*v))
    T=[];Y=[];E=[];n=[]
    for k in o:
        a=np.array(o[k])
        if len(a)<20: continue
        t=a[:,0]; r=a[:,1]-np.nanmedian(a[:,1]); b=a[:,3]-np.nanmedian(a[:,3]); sr,sb=[1.4826*np.nanmedian(np.abs(x)) for x in (r,b)]
        wr=np.where(np.isfinite(r),1/(sr**2+np.nan_to_num(a[:,2],nan=9)**2),0); wb=np.where(np.isfinite(b),1/(sb**2+np.nan_to_num(a[:,4],nan=9)**2),0); w=wr+wb; g=w>0
        y=(np.nan_to_num(r)*wr+np.nan_to_num(b)*wb)[g]/w[g]; d=np.where(np.isfinite(r)&np.isfinite(b),np.abs(r-b),0)[g]; ok=d<4*np.hypot(sr,sb); T.append(t[g][ok]);Y.append(y[ok]);E.append(w[g][ok]**-.5)
    t,y,e=map(np.concatenate,(T,Y,E)); i=np.argsort(t); return t[i],y[i],e[i]
def ogle(v):
    t,y,e=np.loadtxt(f'd/ogle{v}_I_06385.dat').T; t=t%2450000 if t[0]>2e6 else t; y=y-np.median(y); s=1.4826*np.median(np.abs(y)); return t,y,np.maximum(e,s)
def gaia():
    g=[]
    for r in csv.DictReader(open('d/EPOCH_PHOTOMETRY_4661257710687207296')):
        try: g.append((float(r['g_obs_time'])-1802.5+7000,float(r['g_mag'])))
        except ValueError: pass
    g=np.array([x for x in g if np.isfinite(x[1])]).T; y=g[1]-np.median(g[1]); return g[0],y,np.full(len(y),1.4826*np.median(np.abs(y)))
def load(): return {'MACHO':macho(),'OGLE-III':ogle(3),'OGLE-IV':ogle(4),'Gaia':gaia()}
def inner(t): p=((t-TI)/PI)%1; return np.minimum(np.minimum(p,1-p),np.abs(p-.51))
