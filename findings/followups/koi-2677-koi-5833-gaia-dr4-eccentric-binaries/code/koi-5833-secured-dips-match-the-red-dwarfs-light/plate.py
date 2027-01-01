"""KOI-5833 on four LAMOST exposures: plate errors taken out with the other stars. Pipeline speeds (LAMOST DR10 table)."""
import csv,numpy as np
C=299792.458
def rd(b):
    o={}
    for l in open('d/pl%s.txt'%b):
        p=l.split('\t')
        if len(p)>=7 and p[0].strip().isdigit() and p[5].strip():o[int(p[0])%1000]=(float(p[2]),float(p[3]),float(p[4].strip() or 0),float(p[5])*C,0.)
    return o
P={b:rd(b) for b in('249205','347109','350905','351005')};G=list(csv.DictReader(open('field.csv')));ga=np.array([[float(r[k] or 9) for k in('ra','dec','radial_velocity','radial_velocity_error','bp_rp')] for r in G])
mad=lambda x:1.4826*np.median(abs(x-np.median(x)))
def near(f0,f,x,h,skip=None):
    w=np.exp(-.5*((f-f0)/h)**2)
    if skip is not None:w=w.copy();w[skip]=0
    o=np.argsort(x);c=np.cumsum(w[o]);return x[o][np.searchsorted(c,c[-1]/2)]
print('1. against Gaia speeds of the other stars')
for b,f0 in(('249205',172),('347109',59),('350905',172),('351005',172)):
    D=[]
    for f,(r,d,s,v,e) in P[b].items():
        if f==f0 or s<30:continue
        q=np.hypot((ga[:,0]-r)*np.cos(np.radians(d)),ga[:,1]-d)*3600;j=q.argmin()
        if q[j]<2 and .6<ga[j,4]<1.5:D.append((f,v-ga[j,2]))
    D=np.array(D);t=P[b][f0][3]
    for h in(1e4,25):
        v=t-near(f0,D[:,0],D[:,1],h);e=np.array([x-near(f,D[:,0],D[:,1],h,i) for i,(f,x) in enumerate(D)]);print(b,'stars',len(D),'smoothing %g'%h,'raw %.1f corrected %.1f, 68%% of the other stars within %.1f'%(t,v,np.percentile(abs(e),68)))
print('2. same star, same fibre, two nights')
for a,b in(('249205','350905'),('249205','351005'),('350905','351005')):
    K=[f for f in P[a] if f in P[b] and np.hypot((P[a][f][0]-P[b][f][0])*.67,P[a][f][1]-P[b][f][1])*3600<2 and min(P[a][f][2],P[b][f][2])>30];x=np.array([P[b][f][3]-P[a][f][3] for f in K]);K=np.array(K);i=list(K).index(172);o=np.arange(len(K))!=i
    for h in(1e4,25):
        r=x[i]-near(172,K[o],x[o],h);e=np.array([x[j]-near(K[j],K,x,h,j) for j in np.where(o)[0]]);print(a,'->',b,'stars',o.sum(),'smoothing %g'%h,'KOI-5833 change %.1f; others: 68%% within %.1f; as large or larger %d, as negative as -5.5 %d'%(r,np.percentile(abs(e),68),(e>=r).sum(),(e<=-5.5).sum()))
