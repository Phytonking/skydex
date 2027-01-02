"""Chance pairs that pass the final rules: shift one copy of the sample, six ways."""
src=open('dwd/b.py').read().split('P=pairs(0)')[0]; exec(src)
import collections
def pairs2(da,dd):
    Q=cKDTree(xyz(ra+da/3600/np.cos(np.radians(de)),de+dd/3600)); M=Q.sparse_distance_matrix(T,R,output_type='coo_matrix'); o=[]
    for i,j,s in zip(M.row,M.col,M.data):
        s*=206265
        if i==j or s<.65 or abs(px[i]-px[j])>3*math.hypot(ep[i],ep[j]): continue
        p=np.average([px[i],px[j]],weights=[ep[i]**-2,ep[j]**-2]); au=s*1000/p; dv=4.74*math.hypot(pa[i]-pa[j],pd[i]-pd[j])/p; e=4.74*math.sqrt(epa[i]**2+epa[j]**2+epd[i]**2+epd[j]**2)/p
        a=i if G[i]<=G[j] else j
        cr=abs(b[a])<12 and 235<ra[a]<300; pm=math.hypot(pa[a],pd[a])
        if dv>42.1*math.sqrt(1.4/au)+3*e or pm<(50 if cr else 20) or p>1000/30: continue
        n=int(c[i]==c[i])+int(c[j]==c[j]); m=min(pc[i],pc[j])
        if n==0 or (s>=.75 and not m>=1.38) or (n==1 and s<.75): continue
        o.append(s)
    return o
t=0
for d in((30,0),(0,30),(60,0),(0,60),(45,45),(45,-45)): q=pairs2(*d); t+=len(q); print(d,len(q),np.round(sorted(q),1))
print('mean',t/6)
