"""Masses of all three stars from the swings; compared with brightness."""
import re,csv,numpy as np
Q=lambda v:'%.2f (%.2f to %.2f)'%tuple(np.percentile(v,[50,16,84]))
R=list(csv.DictReader(open('fast.csv')));g=lambda k,c:np.array([float(r[c]) for r in R if r['kind']==k])
rng=np.random.default_rng(1);n=40000;inc=np.sin(np.radians(rng.normal(112.4,.9,n)));P=200.5
def masses(K1,K2,e):
    f=1.0361e-7*(1-e*e)**1.5*(K1+K2)**2*P/inc**3;return f*K2,f*K1
def ab(m2,Ka,Kb):
    Ma=m2*Kb/(Ka+Kb);si=((Ka+Kb)/212.91*(5.0653/m2)**(1/3));return Ma,m2-Ma,si
def draw(K1,sK1,e,se,K2,sK2):return rng.normal(K1,sK1,n),rng.normal(K2,sK2,n),rng.normal(e,se,n)
tab=[l.split() for l in open('d/dw.txt')];h=next(j for j,l in enumerate(tab) if l and l[0]=='#SpT');cc=[tab[h].index(x) for x in('Msun','M_G')];D=[]
for l in tab[h+1:h+118]:
    try:D.append((float(l[cc[0]]),float(l[cc[1]])))
    except Exception:pass
D=np.array(sorted(x for x in D if .3<x[0]<2.2));MG=lambda m:np.interp(m,D[:,0],D[:,1])
sp=lambda k,c:1.4826*np.median(abs(g(k,c)-np.median(g(k,c))))
for lab,a,bt in(('spectra alone','all','boot'),('spectra and pulses','allP','bootP')):
    print(lab,'n redrawn',len(g(bt,'e')),{c:'%.3f+-%.3f'%(g(a,c)[0],max(sp(bt,c),np.std(g(bt,c))*.8)) for c in('e','w_deg','T','K1','P','Ka','Kb','K2','share_a','share_b')})
    # masses set by set, so that linked errors are kept
    k=rng.integers(0,len(g(bt,'e')),n);j=lambda c:g(bt,c)[k]+(g(a,c)[0]-np.mean(g(bt,c)));m1,m2=masses(j('K1'),j('K2'),np.clip(j('e'),0,.9));ma,mb,si=ab(m2,j('Ka'),j('Kb'));ok=si<1
    print('   pulsating star',Q(m1),'| pair',Q(m2),'| its stars',Q(ma),Q(mb),'| tilt of inner orbit',Q(np.degrees(np.arcsin(si[ok]))),'| impossible %.1f%%'%(100*(1-ok.mean())))
    m2=1.59*j('K1')/j('K2');ma,mb,si=ab(m2,j('Ka'),j('Kb'));print('   with 1.59 suns for the pulsating star: pair',Q(m2),Q(ma),Q(mb))
m2=rng.normal(2.0,.1,n);kb=bt='bootP';k=rng.integers(0,len(g(bt,'e')),n);ma,mb,si=ab(m2,g(bt,'Ka')[k],g(bt,'Kb')[k]);print('with the pair mass of the entry, 2.0+-0.1:',Q(ma),Q(mb),'tilt',Q(np.degrees(np.arcsin(np.clip(si,0,1)))))
for M2 in(1.9,2.0):
    r=g('allP','Ka')[0]/g('allP','Kb')[0];x,y=M2/(1+r),M2*r/(1+r);print('pair of',M2,': stars %.2f %.2f, M_G %.2f %.2f, together %.2f (entry measures 3.7)'%(x,y,MG(x),MG(y),-2.5*np.log10(10**(-.4*MG(x))+10**(-.4*MG(y)))))
