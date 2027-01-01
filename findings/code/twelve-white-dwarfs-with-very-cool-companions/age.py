import json,numpy as np
from scipy.interpolate import LinearNDInterpolator; from scipy.optimize import least_squares
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
M=[];P=[]
for m in(.4,.5,.6,.7,.8,.9,1.0):
    L=open(f'wd5/cool/Table_Mass_{m}_DA_thick').read().split('\n'); h=next(l for l in L if 'Teff' in l).split(); 
    for l in L:
        v=l.split()
        if len(v)==len(h) and v[0][0].isdigit() and 2500<=float(v[0])<=30000:
            z=dict(zip(h,map(float,v))); P.append((z['G'],z['G_BP']-z['G_RP'],z['g']-z['r'])); M.append((m,z['Teff'],np.log10(z['Age'])))
P=np.array(P); M=np.array(M)
g=LinearNDInterpolator(np.c_[M[:,0],np.log10(M[:,1])*3],np.c_[P,M[:,2]])
def fit(MG,eMG,col,ecol,kind):
    def f(p): 
        v=g(p[0],p[1]); return [9,9] if np.isnan(v).any() else [(v[0]-MG)/eMG,(v[1 if kind=='bprp' else 2]-col)/ecol]
    b=min(((sum(np.square(f((m,np.log10(t)*3)))),m,np.log10(t)*3) for m in np.linspace(.42,.98,15) for t in np.geomspace(3500,15000,40)))
    r=least_squares(f,b[1:],diff_step=1e-3,bounds=([.4,10.3],[1.0,13.2])); v=g(*r.x); return r.x[0],10**(r.x[1]/3),10**v[3]/1e9,2*r.cost
rng=np.random.default_rng(1); X={x['w']['source_id']:x for x in json.load(open('wd5/c17.json'))}
gr={'2966488079752161280':19.046-18.875,'2706480895774745344':19.5435-19.2590}   # blended in BP/RP: NSC (≈SDSS) and PS1 g-r
sib={'2966488079752161280':(9.644,.020)}
out={}
for i in '2966488079752161280 2706480895774745344 3364779771707512064 2967036285081981312 2083055736954942208 6531752007098105088 4527943918622124544 6305318449331112320 2237151299446305408 6102183160704340608 1372804382555189632 6099223374187787904 3968318334306923264'.split():
    w=X[i]['w']; p,ep=sib.get(i,(F(w,'parallax'),F(w,'parallax_error'))); k='gr' if i in gr else 'bprp'; c=gr.get(i,F(w,'bp_rp')); ec=.03 if k=='gr' else np.hypot(.01,.0 if F(w,'phot_g_mean_mag')<18.5 else .03*10**(.4*(F(w,'phot_g_mean_mag')-19.5)))
    R=[]
    for _ in range(60):
        pp=rng.normal(p,ep); mg=F(w,'phot_g_mean_mag')+5*np.log10(pp)-10
        try: q=fit(mg,.03,rng.normal(c,ec),max(ec,.01),k); R.append(q)
        except Exception as e: pass
    R=np.array(R); q=np.percentile(R,[16,50,84],0); out[i]=q.tolist()
    print(i,k,round(c,3),'M %.2f (%.2f-%.2f) T %.0f (%.0f-%.0f) cool %.2f (%.2f-%.2f) Gyr chi %.1f'%(q[1,0],q[0,0],q[2,0],q[1,1],q[0,1],q[2,1],q[1,2],q[0,2],q[2,2],q[1,3]),flush=True)
json.dump(out,open('wd5/age.json','w'))
