"""Moon places under other choices. Start = the blind place of two.py. usage: variants.py"""
from two import *
T=pickle.load(open('d/two.pkl','rb'))
B3={k:v[:3] for k,v in BS.items()}
def var1(a):
    name,v=a; C,B,fr=P,BS,[f for f in g if f['visit']==v]; m2=False
    if name=='no charge correction': fr=[f for f in gt if f['visit']==v]
    if name=='F350LP only': fr=[f for f in fr if f['filt']=='F350LP']
    if name=='F606W/F814W only': fr=[f for f in fr if f['filt']!='F350LP']
    if name=='odd frames': fr=fr[::2]
    if name=='even frames': fr=fr[1::2]
    if name=='no focus patterns': B=B3
    if name=='moon as wide as Gonggong': m2=True
    if name=='own star image': C=T['CG'][v]
    s=Visit(fr,C,B);s.msh=m2; s.fit(); s.fit(T['M'][v].d,n=8); return name,v,s.d,np.sqrt(np.diag(s.V)),s.V[:2,:2],s.q,s.chi2/s.n
NAMES=['main','own star image','no charge correction','F350LP only','F606W/F814W only','odd frames','even frames','no focus patterns','moon as wide as Gonggong']
if __name__=='__main__':
    with Pool(9) as p: r=p.map(var1,[(n,v) for n in NAMES for v in D],chunksize=1)
    pickle.dump(r,open('d/variants.pkl','wb'))
    with open('places.csv','w') as o:
        o.write('choice,date,east_mas,north_mas,err_east,err_north,ratio_F350LP,ratio_other,chi2_per_n\n')
        for n,v,d,e,V,q,c in r: ot=[x for k,x in q.items() if k!='F350LP']; o.write(f"{n},{D[v]},{d[0]:.1f},{d[1]:.1f},{e[0]:.1f},{e[1]:.1f},{q.get('F350LP',np.nan):.4f},{ot[0] if ot else np.nan:.4f},{c:.3f}\n")
    print(open('places.csv').read())
