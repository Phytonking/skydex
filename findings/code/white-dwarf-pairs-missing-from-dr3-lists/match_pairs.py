import json,math,numpy as np,collections; from scipy.spatial import cKDTree
A=json.load(open('dwd/a.json')); D={r['source_id']:r for r in A}; A=list(D.values()); g=lambda k:np.array([float(r[k]) if r[k] not in('','None') else np.nan for r in A])
ra,de,px,ep,pa,epa,pd,epd,G,c,pc,epc=[g(k) for k in 'ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error phot_g_mean_mag bp_rp pseudocolour pseudocolour_error'.split()]; b=g('b')
def xyz(r,d): r,d=np.radians(r),np.radians(d); return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
T=cKDTree(xyz(ra,de)); R=5/206265
def pairs(dd):
    o=[]; Q=cKDTree(xyz(ra,de+dd/3600)); M=Q.sparse_distance_matrix(T,R,output_type='coo_matrix')
    for i,j,s in zip(M.row,M.col,M.data):
        if i==j or (dd==0 and i>j): continue
        s*=206265
        if s<.15 and dd==0: continue
        if abs(px[i]-px[j])>3*math.hypot(ep[i],ep[j]): continue
        p=np.average([px[i],px[j]],weights=[ep[i]**-2,ep[j]**-2]); au=s*1000/p; dv=4.74*math.hypot(pa[i]-pa[j],pd[i]-pd[j])/p; e=4.74*math.sqrt(epa[i]**2+epa[j]**2+epd[i]**2+epd[j]**2)/p
        if dv>42.1*math.sqrt(1.4/au)+3*e: continue
        a,f=(i,j) if G[i]<=G[j] else (j,i); o.append((a,f,s,p,au,dv,e))
    return o
P=pairs(0)
def typ(a,f,s):
    wd=lambda k:c[k]==c[k]; n=int(wd(a))+int(wd(f))
    if n==2: return 'both'
    if n==0: return 'none'
    o=f if wd(a) else a
    if s<.75: return 'close'
    return 'pcwd' if pc[o]>=1.45 else 'pcred' if pc[o]==pc[o] else 'nopc'
print('pairs',len(P),collections.Counter(typ(*q[:3]) for q in P))
for d in(30,-30,60,-60): q=pairs(d); print('shift',d,len(q),collections.Counter(typ(*x[:3]) for x in q))
MG=G+5*np.log10(px)-10; O=[dict(a=A[a],f=A[f],sep=s,plx=p,au=au,dv=dv,edv=e,t=typ(a,f,s),MA=MG[a],MF=MG[f]) for a,f,s,p,au,dv,e in P]
json.dump(O,open('dwd/b.json','w')); print(np.histogram([p['sep'] for p in O],[.15,.4,.65,1,1.5,2,3,4,5]))
print('by galactic latitude / RA: real, shifted30')
q=pairs(30)
cr=lambda a:(abs(b[a])<12) and 235<ra[a]<300
gt=lambda L,k:collections.Counter(typ(*x[:3]) for x in L if cr(x[0])==k)
print('crowded',gt(P,True),gt(q,True)); print('rest',gt(P,False),gt(q,False))
snr=lambda x:min(px[x[0]]/ep[x[0]],px[x[1]]/ep[x[1]]); pm=lambda x:math.hypot(pa[x[0]],pd[x[0]])
for lo in(0,10,15,20,30,50): print('pm>',lo,sum(pm(x)>lo for x in P),sum(pm(x)>lo for x in q))
