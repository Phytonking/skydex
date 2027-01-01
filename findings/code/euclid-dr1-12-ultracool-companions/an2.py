import json,numpy as np
R=json.load(open('bd/cand.json'))
# strict UCD colours: stellar compactness, redder with fainter MJ; AB mags
def ok(r):
    vj=r['v']-r['j']; 
    return -3.25<r['mu']<-2.5 and vj>3.0 and 11.5<r['MJ']<18.5 and abs(r['MJ']-np.interp(vj,[2.8,3.2,3.6,4.0,4.5,5.5],[12.0,13.0,14.0,15.0,15.6,16.5]))<1.3
for a,b in((1,3),(3,6),(6,15),(15,30),(30,60)): print(a,b,[sum(ok(r) and r['fk']==k and a<=r['sep']<b for r in R) for k in(0,1)])
for r in sorted(R,key=lambda r:(r['fk'],r['sep'])):
    if ok(r): print('FAKE' if r['fk'] else 'real',f"{r['s']} G{r['G']:.1f} plx{r['plx']:.1f} sep{r['sep']:.1f} au{r['au']:.0f} V{r['v']:.1f} J{r['j']:.2f} V-J{r['v']-r['j']:.2f} z-J{r['z']-r['j']:.1f} Y-J{r['y']-r['j']:.2f} J-H{r['j']-r['h']:.2f} MJ{r['MJ']:.1f} mu{r['mu']:.1f} {r['ra']:.5f} {r['dec']:.5f} g{r['gid']}")
