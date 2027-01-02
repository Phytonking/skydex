"""Size of the wave in green against red light: dark spots dim green light more than red, an egg shape beside a blue white dwarf does the opposite."""
import csv,numpy as np
import light
from steady import wave
def z(path,ra,de):
    R=list(csv.DictReader(open(path)));o={}
    for c in 'gri':
        T,Y,E=[],[],[]
        for k in {r['oid'] for r in R if r['filtercode']=='z'+c}:
            q=[r for r in R if r['oid']==k and int(r['catflags'])==0 and np.isfinite(float(r['mjd'])) and np.isfinite(float(r['exptime'] or 'nan'))]
            if len(q)<30:continue
            g=np.array([float(r['mag']) for r in q]);T+=list(light.b(np.array([float(r['mjd'])+float(r['exptime'])/172800 for r in q]),ra,de));Y+=list(10**(-.4*(g-np.median(g))));E+=[float(r['magerr'])*.921 for r in q]
        if len(T)>60:o[c]=light.clean(*map(np.array,(T,Y,E)))
    return o
def amp(D,P,ref='r'):
    p,C,_=wave(*D[ref],P);u=p[1:]/np.hypot(*p[1:]);o={}
    for c in D:q,K,_=wave(*D[c],P);o[c]=(100*q[1:]@u,100*(u@K[1:,1:]@u)**.5)
    return o
def line(nm,P,a):
    g=a.get('g');r=a['r'];i=a.get('i');s='%-20s %.3f min: green %s, red %.1f+-%.1f%%, near infrared %s'%(nm,P*1440,'%.1f+-%.1f%%'%g if g else '-',*r,'%.1f+-%.1f%%'%i if i else '-')
    if g:q=g[0]/r[0];s+=' | green/red %.2f +- %.2f'%(q,abs(q)*np.hypot(g[1]/g[0],r[1]/r[0]))
    print(s)
if __name__=='__main__':
    PC={l.split()[0]:float(l.split('cycle')[1].split()[0]) for l in open('steady.txt') if ' cycle ' in l and 'wander' in l}
    print('the seven: wave twice per orbit')
    for n,nm,ra,de,mjd,ex,cyc in light.S:
        D=z(f'd/z/{n}.csv',ra,de);P=PC.get(nm,cyc)/1440;line(nm,P,amp(D,P))
        if n in('1150','1248','0308'):line('   once per orbit',2*P,amp(D,2*P))
    K={r['source_id']:r for r in csv.DictReader(open('class.csv'))}
    print('comparison stars')
    for l in open('ten.txt'):
        i,ra,de=l.split();D=z(f'd/cz/{i}.csv',float(ra),float(de));D.update({c:v for c,v in z(f'd/cgz/{i}.csv',float(ra),float(de)).items() if c!='r'});line(i,PC[i]/1440,amp(D,PC[i]/1440));k=K.get(i);print('      Gaia scores: stretched %s, spots %s, eclipsing %s'%tuple((k[c] or '-')[:5] for c in('prob_ell','prob_solarlike','prob_ecl')) if k else '      no Gaia score')
