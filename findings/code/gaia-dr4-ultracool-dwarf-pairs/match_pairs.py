import json,math,collections,numpy as np; from scipy.spatial import cKDTree
D={}
for f in('cuc/c.json','cuc/a.json'):
    for r in json.load(open(f)): D.setdefault(r['source_id'],r)
A=list(D.values()); g=lambda k:np.array([float(r[k]) if r.get(k) not in('',None,'None') else np.nan for r in A]); print(len(A),list(A[0]))
ra,de,px,ep,pa,epa,pd,epd,G,c=[g(k) for k in 'ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error phot_g_mean_mag bp_rp'.split()]
def xyz(r,d): r,d=np.radians(r),np.radians(d); return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
s_=lambda a,d:(math.sin(math.radians(d))*math.sin(math.radians(27.128))+math.cos(math.radians(d))*math.cos(math.radians(27.128))*math.cos(math.radians(a-192.859)))
T=cKDTree(xyz(ra,de)); MG=G+5*np.log10(px)-10
def pairs(da,dd):
    Q=cKDTree(xyz(ra+da/3600/np.cos(np.radians(de)),de+dd/3600)); M=Q.sparse_distance_matrix(T,10/206265,output_type='coo_matrix'); o=[]; z=da==dd==0
    for i,j,s in zip(M.row,M.col,M.data):
        if i==j or (z and i>j): continue
        s*=206265
        if s<.15 or abs(px[i]-px[j])>3*math.hypot(ep[i],ep[j]): continue
        p=np.average([px[i],px[j]],weights=[ep[i]**-2,ep[j]**-2]); au=s*1000/p; dv=4.74*math.hypot(pa[i]-pa[j],pd[i]-pd[j])/p; e=4.74*math.sqrt(epa[i]**2+epa[j]**2+epd[i]**2+epd[j]**2)/p
        if dv>42.1*math.sqrt(1.5/au)+3*e: continue
        a,f=(i,j) if G[i]<=G[j] else (j,i)
        if MG[a]<8 or any(c[k]==c[k] and MG[k]>6+5*c[k] for k in(a,f)): continue
        pm=math.hypot(pa[a],pd[a])
        if pm<20 or (pm<50 and abs(math.degrees(math.asin(s_(ra[a],de[a]))))<12 and 235<ra[a]<300): continue
        o.append((a,f,s,p,au,dv,e))
    return o
if __name__=='__main__':
    P=pairs(0,0); print('pairs',len(P)); print('chance',[len(pairs(*d)) for d in((30,0),(0,30),(60,0),(0,60),(45,45),(45,-45))])
    eb=np.load('refs/eb/ids.npz'); E=set(zip(eb['s1'].tolist(),eb['s2'].tolist())); O=[]
    for a,f,s,p,au,dv,e in P:
        i,j=int(A[a]['source_id']),int(A[f]['source_id'])
        if (i,j) in E or (j,i) in E: continue
        O.append(dict(a=A[a],f=A[f],sep=s,plx=p,au=au,dv=dv,edv=e,MA=MG[a],MF=MG[f]))
    json.dump(O,open('rdp/a.json','w')); print('not in El-Badry by number',len(O),np.histogram([p['sep'] for p in O],[.15,.4,.65,1,1.5,2,3,5,10]))
