import json,sys,math,numpy as np; sys.path[:0]=['lib','wob','hvy','tri']; import importlib.util as U; _s=U.spec_from_file_location('tri_h','tri/h.py'); h=U.module_from_spec(_s); sys.modules['tri_h']=h; _s.loader.exec_module(h)
from f import mass,rvshape; H={x['id']:x for x in json.load(open('tri/h.json'))}; S={s['source_id']:s for s in json.load(open('tri/src.json'))}
d=[(H[i]['p'],H[i]['dark']['plx'],float(S[H[i]['mate']]['parallax'])) for i in open('tri/fin.txt').read().split() if float(S[H[i]['mate']]['parallax_error'])<.05]
d=np.array(d); print('pairs with a good neighbour parallax',len(d),'median |Gaia-neighbour| %.3f  |orbit fit-neighbour| %.3f mas; closer after the orbit: %d'%(np.median(abs(d[:,0]-d[:,2])),np.median(abs(d[:,1]-d[:,2])),(abs(d[:,1]-d[:,2])<abs(d[:,0]-d[:,2])).sum()))
TT=np.array(sorted({(x['M'],x['m']) for x in H.values()})); rng=np.random.default_rng(3)
for i in('1199294713178394496','5623369658110973696'):
    x=H[i]; R=h.rv(i); 
    for nm in('dark','free'):
        f=x[nm]; X=np.array(f['x']); C=np.array(f['C']); M=x['G']-5*math.log10(100/f['plx']); m1=float(np.interp(M,TT[:,0],TT[:,1])); g=lambda m:mass(f['a']/f['q'],f['P'],f['plx'],m); D=[]
        for y in rng.multivariate_normal(X,(C+C.T)/2,2000,check_valid='ignore'):
            if nm=='dark': y[13]=1
            if not .1<y[13]<2: continue
            a,inc=h.O.campbell(*y[8:12]); D.append((mass(a/y[13],math.exp(y[0]),y[5],m1*rng.normal(1,.07)),y[1],math.exp(y[0]),inc,y[13]))
        D=np.array(D,float); pc=np.nanpercentile(D,[2.5,16,50,84,97.5],axis=0); print('\n',i,nm,'plx %.2f M_G %.2f m1 %.2f K %.2f vsys %.2f chi pos %.1f vel %.1f tot %.1f'%(f['plx'],M,m1,f['K'],X[12],f['cr'],f['cz'],f['tot'])); 
        for n,c in zip(('m2','e','P','inc','q'),pc.T): print('  ',n,np.round(c,3))
    f=x['dark']; X=np.array(f['x']); pv=lambda t:X[12]+f['K']*f['sg']*rvshape(np.atleast_1d(np.array(t,float)),f['P'],f['e'],f['T'],X[8:12])
    for t,v,e in R: print('  %.3f %.2f +- %.2f model %.2f'%(t+2017.5,v,e,pv(t)[0]))
    if i[0]=='1': print('LAMOST 2016-03-27 measured -21.75+-3.9 model',pv(2016+87/366-2017.5))
    # q scan
    import copy
    d=h.O.reduce_epochs(h.rows(i)); s=np.hypot(d['s'],x['fl']); e=np.hypot(R[:,2],.3); print('  normal-star test: companion light fraction for one normal star of the same mass -> q near 0; fits at fixed q:')
    for q0 in(.1,.3,.5,.7,.85,1.):
        src=x['free']; Rb=R
        # fix q by scaling: reuse joint() with prior centred on q0
        import types
        code=open('tri/h.py').read().split('def joint')[1].split('def go')[0].replace('(x[13]-1)/1e-4',f'(x[13]-{q0})/1e-4').replace('c,np.median(R[:,1]),1.]',f'c,np.median(R[:,1]),{q0}]'); ns=dict(h.__dict__); exec('def joint'+code,ns)
        r=ns['joint'](d,s,R,e,(f['P'],f['e'],f['T'],np.r_[X[3:8],X[8:12]]),False,f['sg']); print('   q %.2f total chi2 %.1f m2 %.2f'%(q0,r['tot'],mass(r['a']/q0,r['P'],r['plx'],m1)))
