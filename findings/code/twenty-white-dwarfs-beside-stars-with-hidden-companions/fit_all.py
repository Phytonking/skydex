import json,csv,sys,numpy as np
src=open('wd5/age.py').read().split("rng=np.random")[0]; exec(src)
K=json.load(open('hid/k.json')); rng=np.random.default_rng(1)
print(list(K[0])); print({k:K[0]['w'][k] for k in list(K[0]['w'])[:40]})
for x in K:
    w=x['w']; o=x['o']; p,ep=F(w,'parallax'),F(w,'parallax_error')
    if F(o,'parallax_error')<ep and abs(F(o,'parallax')-p)<3*np.hypot(ep,F(o,'parallax_error')): p,ep=F(o,'parallax'),F(o,'parallax_error')
    c=F(w,'bp_rp'); R=[]
    for _ in range(40):
        try: R.append(fit(F(w,'phot_g_mean_mag')+5*np.log10(rng.normal(p,ep))-10,.03,rng.normal(c,.03),.03,'bprp'))
        except Exception: pass
    if len(R)<20: print(x['gf'],'no fit',c); continue
    q=np.percentile(R,[16,50,84],0); x['fit']=q.tolist(); x['MGw']=F(w,'phot_g_mean_mag')+5*np.log10(p)-10
    print(x['gf'],f"MG {x['MGw']:.2f} col {c:.2f} pc {w.get('pseudocolour')} M {q[1,0]:.2f}({q[0,0]:.2f}-{q[2,0]:.2f}) T {q[1,1]:.0f} cool {q[1,2]:.2f}({q[0,2]:.2f}-{q[2,2]:.2f}) chi {q[1,3]:.1f} sep {x['sep']:.1f}",flush=True)
json.dump(K,open('hid/k2.json','w'))
