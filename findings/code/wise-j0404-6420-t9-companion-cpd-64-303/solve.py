import json,numpy as np; from astropy.time import Time; from astropy.coordinates import get_body_barycentric
P=json.load(open('t9/pos.json')); ra,de=np.radians(61.1808),np.radians(-64.3419)
def pf(t): e=get_body_barycentric('earth',Time(t,format='jyear',scale='tdb')).xyz.to('au').value; return np.array([e[0]*np.sin(ra)-e[1]*np.cos(ra),e[0]*np.cos(ra)*np.sin(de)+e[1]*np.sin(ra)*np.sin(de)-e[2]*np.cos(de)])
star={'A':(-39.486,-46.858,50.655),'B':(-38.990,-54.227,50.641)}; mA,mB=.62,.20; bary=np.array([(mA*star['A'][k]+mB*star['B'][k])/(mA+mB) for k in range(3)])
def fit(P,eh,ee,extra=None,fix=None):
    M=[];Y=[];S=[]
    for p in P:
        F=pf(p['t']); s=eh if not p['f'].startswith('euc') else ee; t=p['t']-2018
        M+=[[1,0,t,0,F[0]],[0,1,0,t,F[1]]]; Y+=[p['x']*1e3,p['y']*1e3]; S+=[s,s]
    M,Y,S=map(np.array,(M,Y,S))
    if fix is not None: Y=Y-M[:,4]*fix; M=M[:,:4]
    A=M/S[:,None]; C=np.linalg.inv(A.T@A); b=C@A.T@(Y/S); r=(Y-M@b)/S; return b,C,r
E=[p for p in P if p['f'].startswith('euc')]; HS=[p for p in P if not p['f'].startswith('euc')]
e1=dict(f='euc',t=E[0]['t'],x=np.mean([p['x'] for p in E]),y=np.mean([p['y'] for p in E])); print('Euclid Y,J,H spread mas',np.std([p['x'] for p in E])*1e3,np.std([p['y'] for p in E])*1e3)
for lab,eh,ee in(('HST 6, Euclid 12',6,12),('HST 10, Euclid 20',10,20)):
    b,C,r=fit(HS+[e1],eh,ee); s=np.sqrt(np.diag(C)); print(lab,'| pm',b[2:4].round(2),'+-',s[2:4].round(2),'parallax',b[4].round(1),'+-',s[4].round(1),'chi2',(r**2).sum().round(1),'dof',len(r)-5,'res',(r*np.repeat([eh]*len(HS)+[ee],2)).round(0))
    dv=np.hypot(*(b[2:4]-bary[:2])); print('   minus system mean motion',(b[2:4]-bary[:2]).round(1),'=',(dv*.00474*19.74).round(2),'km/s; minus A',(b[2:4]-star['A'][:2]).round(1),'minus B',(b[2:4]-star['B'][:2]).round(1),'parallax diff sigma',((b[4]-50.65)/s[4]).round(2))
    b,C,r=fit(HS+[e1],eh,ee,fix=50.65); s=np.sqrt(np.diag(C)); print('   parallax fixed to star: pm',b[2:4].round(2),'+-',s[2:4].round(2),'chi2',(r**2).sum().round(1))
    b,C,r=fit(HS+[e1],eh,ee,fix=44.8); print('   parallax 44.8 fixed: pm',b[2:4].round(2),'chi2',(r**2).sum().round(1))
b,C,r=fit(HS,8,12,fix=50.65); print('Hubble only, star parallax: pm',b[2:4].round(2),np.sqrt(np.diag(C))[2:4].round(2))
G=6.674e-11; a=1022.5*19.74; v=29.78*np.sqrt(2*(mA+mB)/a); print('system mean motion',bary.round(2),'escape speed km/s at projected sep',round(v,2),'=',round(v/.00474/19.74,1),'mas/yr')
