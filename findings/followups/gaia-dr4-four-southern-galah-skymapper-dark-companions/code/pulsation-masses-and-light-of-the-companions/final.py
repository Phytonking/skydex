"""Everything together at the measured offset: giant mass, companion mass if dark, light of the companion, light an equal pair of dwarfs would give."""
import csv,numpy as np
rd=lambda f:list(csv.DictReader(open(f)));Z,eZ=.053,.003
ms={r['star']:r for r in rd('mass.csv')};L=rd('light.csv');O=rd('orbm.csv');S={r['source_id']:r for r in rd('d/src.csv')}
tb=[l.split() for l in open('d/dw.txt')];h=next(i for i,l in enumerate(tb) if l and l[0]=='#SpT');c=[tb[h].index(x) for x in('Msun','M_G')];dw=[]
for l in tb[h+1:h+118]:
    try:dw.append((float(l[c[0]]),float(l[c[1]])))
    except Exception:pass
dw=np.array(sorted(x for x in dw if .1<x[0]<1.5));MG=lambda m:np.interp(m,dw[:,0],dw[:,1])
ID={'A':('4677064873898524800','38843858',.038),'B':('5478052665165275776','150247346',.069),'C':('5286476512216959232','167525114',.077),'D':('6362128458495488512','401623248',.138),'E':('5468674518174169984','193159062',.093)}
w=csv.writer(open('final.csv','w'));w.writerow('star,tic,giant_msun,err,companion_if_dark,err,companion_any_light,light_pct,err,pair_light_pct,single_dwarf_light_pct,cost_dark'.split(','))
T=[]
for k,(i,t,E) in ID.items():
    r=ms[k];a,ea,b,eb=[float(r[x]) for x in('mass_dnu','err')]+[float(list(r.values())[5]) ,0];vals=open('mass.csv').read().splitlines();row=next(v.split(',') for v in vals if v.startswith(k));a,ea,b,eb=map(float,row[3:7])
    if k in 'BE':M,eM={'B':(1.32,.10),'E':(1.40,.13)}[k]
    else:q=np.array([ea,eb])**-2.;M=(a*q[0]+b*q[1])/q.sum();eM=max(q.sum()**-.5,.06,abs(a-b)/2)
    l=[x for x in L if x['star']==k][1:];z=np.array([float(x['offset_mas']) for x in l]);g=lambda c,q:np.interp(q,z,[float(x[c]) for x in l]);m0=float(l[0]['giant_msun'])
    o=[x for x in O if x['star']==k];sl=np.interp(M,[float(x['giant_msun']) for x in o],[float(x['companion_msun']) for x in o])/np.interp(m0,[float(x['giant_msun']) for x in o],[float(x['companion_msun']) for x in o])
    dark=g('companion_dark',Z)*sl;ed=np.sqrt((np.interp(M+eM,[float(x['giant_msun']) for x in o],[float(x['companion_msun']) for x in o])-np.interp(M,[float(x['giant_msun']) for x in o],[float(x['companion_msun']) for x in o]))**2+np.interp(M,[float(x['giant_msun']) for x in o],[float(x['err_at_fixed_giant']) for x in o])**2)
    fr=g('companion_free',Z)*sl;f=g('light_share',Z);ef=np.hypot(g('light_err',Z),abs(g('light_share',Z+eZ)-f));p=float(S[i]['parallax'])+Z;Mg=float(S[i]['phot_g_mean_mag'])-5*np.log10(100/p)-2.7*E
    F=lambda m,n:(lambda x:x/(1+x))(n*10**(-.4*(MG(m/n)-Mg)));pair,one=F(fr,2),F(fr,1)
    print(f"{k} TIC {t}: giant {M:.2f}+-{eM:.2f} M_G {Mg:.2f} | dark: {dark:.2f}+-{ed:.2f} | light free: {fr:.2f} light {100*f:.1f}+-{100*ef:.1f}% | pair would give {100*pair:.1f}%, one dwarf {100*one:.0f}% | dark off by {f/ef:.1f} sigma, pair {(f-pair)/ef:+.1f}, dark costs {g('cost_dark',Z):.1f}")
    w.writerow([k,t]+[round(float(x),3) for x in(M,eM,dark,ed,fr,100*f,100*ef,100*pair,100*one,g('cost_dark',Z))]);T.append((f,ef,pair))
T=np.array(T)
for n,q in(('four of the entry',T[:4]),('all five',T)):
    W=q[:,1]**-2.;print(n,'mean light %.2f+-%.2f%%; chi2 if dark %.1f, if pairs %.1f (n=%d)'%(100*np.sum(q[:,0]*W)/W.sum(),100*W.sum()**-.5,np.sum((q[:,0]/q[:,1])**2),np.sum(((q[:,0]-q[:,2])/q[:,1])**2),len(q)))
