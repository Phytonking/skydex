# Standard library only. Inputs: dr4_rows.csv (rows copied from Gaia DR4 tables), table.csv (the entry's file).
import csv,math,random
random.seed(1)
S=list(csv.DictReader(open('table.csv',encoding='utf-8')))
R=list(csv.DictReader(open('dr4_rows.csv',encoding='utf-8')))
REF=2457936.875  # DR4 reference epoch J2017.5
G3=1731.46       # au/d -> km/s
def kepM(nu,e):
    E=2*math.atan2(math.sqrt(1-e)*math.sin(nu/2),math.sqrt(1+e)*math.cos(nu/2))
    return E-e*math.sin(E)
def chol(C):
    n=len(C);L=[[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            s=C[i][j]-sum(L[i][k]*L[j][k] for k in range(j))
            L[i][j]=math.sqrt(max(s,1e-12)) if i==j else s/L[j][j]
    return L
def corr(s,n):
    v=[float(x) for x in s.strip('()').split(',')]
    C=[[float(i==j) for j in range(n)] for i in range(n)];k=0
    for j in range(1,n):
        for i in range(j):
            C[i][j]=C[j][i]=v[k];k+=1
    return C
def wrap(x): return (x+0.5)%1-0.5
print('--- inner SB1 orbit of DR4 against the TESS time of minimum (cycles; + = TESS late)')
for s in S:
    for r in R:
        if r['source_id']!=s['gaia_dr3'] or r['solution_type']!='SB1' or r['table']!='nss_two_body_orbit': continue
        # parameter order of the SB1 correlation vector: P, gamma, K, e, omega, T0
        P,e,w,T0=(float(r[k]) for k in ('period','eccentricity','arg_periastron','t_periastron'))
        sig=[float(r['period_error']),float(r['center_of_mass_velocity_error']),float(r['semi_amplitude_primary_error']),
             float(r['eccentricity_error']),float(r['arg_periastron_error']),float(r['t_periastron_error'])]
        L=chol(corr(r['correlations'],6))
        tm=2400000+float(s['epoch_min_bjd_tdb']) if float(s['epoch_min_bjd_tdb'])<2400000 else float(s['epoch_min_bjd_tdb'])
        Pt=float(s['p_tess_d'])
        def off(P,e,w,T0):
            tc=REF+T0+P*kepM(math.pi/2-math.radians(w),e)/(2*math.pi)
            n=round((tm-tc)/Pt)
            return (tm-n*Pt-tc)/P, n
        o0,ncyc=off(P,e,w,T0); best=wrap(o0)
        pte=float(s['p_tess_err_d'])
        d=[]
        for _ in range(4000):
            z=[random.gauss(0,1) for _ in range(6)]
            x=[sum(L[i][k]*z[k] for k in range(i+1))*sig[i] for i in range(6)]
            ee=min(0.95,abs(e+x[3]))
            d.append(wrap(off(P+x[0],ee,w+x[4],T0+x[5])[0]-best+ncyc*random.gauss(0,pte)/P))
        err=math.sqrt(sum(v*v for v in d)/len(d))
        half=(best+0.25)%0.5-0.25
        print(s['gaia_dr3'],s['type'],'P=%.6f off=%+.4f (mod half cycle %+.4f) +/- %.4f'%(P,best,half,err),'entry DR3:',s['phase_offset_cycles'])
print('--- outer orbits: minimum companion mass (dark companion) and predicted K of the inner pair')
for sid in ('5254162307856007552','3372452060766154880'):
    rows=[r for r in R if r['source_id']==sid]
    o=[r for r in rows if r['solution_type']=='Orbital'][0]
    rv=[r for r in rows if r['table']=='rvs_two_body_orbit'][0]
    m=[r for r in rows if r['table']=='nss_masses' and r['combination_method']=='SB1_M1'][0]
    v=lambda k:(float(o[k]),float(o[k+'_error']))
    a,plx,P,i,e=v('semi_major_axis'),v('parallax'),v('period'),v('inclination'),v('eccentricity')
    m1=float(m['m1']);m2=float(m['m2_lower'])
    def solve(f,M):
        x=0.1
        for _ in range(100): x=(f*(M+x)**2)**(1/3)
        return x
    g=lambda p:random.gauss(*p)
    mm=[];kk=[]
    for _ in range(20000):
        A=g(a)/g(plx); Pd=g(P); inc=math.radians(g(i)); ec=abs(g(e))
        mm.append(solve(A**3/(Pd/365.25)**2, random.gauss(m1,0.1*m1)+m2))
        kk.append(2*math.pi*A*math.sin(inc)/Pd/math.sqrt(1-ec*ec)*G3)
    q=lambda x:(sorted(x)[len(x)//2],sorted(x)[int(.16*len(x))],sorted(x)[int(.84*len(x))])
    K=(float(rv['semi_amplitude_primary']),float(rv['semi_amplitude_primary_error']))
    kq=q(kk)
    print(sid,'a0=%.4f au'%(a[0]/plx[0]),'inner pair >= %.2f Msun'%(m1+m2),
          'outer >= %.3f (%.3f-%.3f)'%q(mm),
          'K predicted %.2f (%.2f-%.2f), LIA %.2f +/- %.2f'%(kq+K),
          'LIA P=%s e=%s'%(rv['period'][:6],rv['eccentricity'][:5]))
