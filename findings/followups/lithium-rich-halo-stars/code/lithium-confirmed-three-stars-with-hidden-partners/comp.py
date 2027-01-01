"""Lithium stars against their 20 twins, line by line. Error and chance: every twin takes the place of the lithium star in turn."""
import csv,numpy as np
R=list(csv.DictReader(open('lines.csv')));S={r['gaia_dr3']:r for r in csv.DictReader(open('entry/stars.csv'))};O={r['gaia_dr3']:r for r in csv.DictReader(open('entry/sodium.csv'))}
K=[k for k in R[0] if k not in('li_star','gaia','vrad','distance') and not k.endswith('_e')];G={}
for r in R:G.setdefault(r['li_star'],[]).append(r)
V={i:{k:np.array([float(r[k]) for r in g]) for k in K} for i,g in G.items()};v={i:float(g[0]['vrad']) for i,g in G.items()}
print('LITHIUM: star, entry, mine (error), strongest of 20 twins, strongest of 16 empty places in error bars')
n=0;rat=[]
for i,g in G.items():
    e=float(S[i]['lithium_line_A'])*1000;m=float(g[0]['Li']);s=float(g[0]['Li_e']);t=V[i]['Li'][1:];fk=max(float(g[0][f'fake{j}'])/max(float(g[0][f'fake{j}_e']),.1) for j in range(16));n+=m/s>4;rat.append(m/e);print(i,'%.0f'%e,'%.0f (%.0f) %.1f'%(m,s,m/s),'| twins %.0f median %.0f'%(np.nanmax(t),np.nanmedian(t)),'| %.1f'%fk,S[i]['note'][:40])
print('above 4 errors',n,'of',len(G),'| mine/entry median %.2f'%np.median(rat))
rng=np.random.default_rng(0)
def test(ids,k):
    d=[];tw=[]
    for i in ids:
        x=V[i][k];t=x[1:];
        if not np.isfinite(x[0]):continue
        d.append(x[0]-np.nanmedian(t));tw.append([t[j]-np.nanmedian(np.delete(t,j)) for j in range(len(t)) if np.isfinite(t[j])])
    d=np.array(d);nu=np.array([np.median([rng.choice(a) for a in tw]) for _ in range(3000)]);return np.median(d),nu.std(),(d>0).sum(),len(d),(abs(nu-nu.mean())>=abs(np.median(d)-nu.mean())).mean()
cl=[i for i in G if not S[i]['note'].startswith('unclear')];fast=[i for i in cl if abs(v[i])>120];new=[i for i in fast if i not in O]
grp={'fast, all clear':fast,'fast, entry first group':[i for i in fast if O.get(i,{}).get('group')=='first'],'fast, entry other group':[i for i in fast if O.get(i,{}).get('group') not in('first',None)],'fast dwarfs/turn-off (log g>3.5)':[i for i in fast if float(S[i]['logg'])>3.5],'all clear (side test)':cl}
out=[]
for nm,ids in grp.items():
    print(f'\n{nm}: {len(ids)} stars')
    for k in [k for k in K if not k.startswith('fake')]:
        a,s,h,n,p=test(ids,k);print(f'  {k:9s} {a:+7.0f} +- {s:4.0f} mA  higher {h}/{n}  chance {p:.3f}');out.append([nm,k,round(a,1),round(s,1),h,n,round(p,4)])
    z=[test(ids,f'fake{j}') for j in range(16)];print('  16 empty places: middle %+.1f, scatter %.1f, largest %.1f in errors'%(np.median([a[0] for a in z]),np.std([a[0]/a[1] for a in z]),max(abs(a[0]/a[1]) for a in z)))
w=csv.writer(open('comp.csv','w'));w.writerow('group,line,difference_mA,error,higher,stars,chance'.split(','));w.writerows(out)
