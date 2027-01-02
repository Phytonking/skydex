"""Chart: wander of the beat against green/red size of the wave."""
import csv,re
W={l.split()[0]:float(l.split('wander')[1].split()[0]) for l in open('steady.txt') if 'wander' in l and ' cycle ' in l and 'comparison' not in l}
L=open('colour.txt').read().split('\n');q={}
for l in L:
    if 'green/red' in l and 'once' not in l:q[l.split()[0]]=float(l.split('green/red')[1].split()[0])
K={r['source_id']:r for r in csv.DictReader(open('class.csv'))};v=lambda r,c:float(r[c] or 0)
spot=[i for i,r in K.items() if v(r,'prob_solarlike')>.6 and v(r,'prob_ell')<.3 and v(r,'prob_ecl')<.3]
print('confident spotted stars:',[(i,W[i],q[i]) for i in spot])
def w(n,I):open(n,'w').write('wander,ratio\n'+''.join('%.3f,%.2f\n'%(W[i],q[i]) for i in I))
w('c_spot.csv',spot);w('c_pair.csv',['J1041+5004','J1618+5604','J1248+5408','J0308-0054']);w('c_two.csv',['J1150+5218','J1734+1347'])
