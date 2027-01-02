"""Eclipse times in TESS: one clock plus a wobble shared by both kinds of eclipse; which periods fit?"""
import csv,numpy as np
R=list(csv.DictReader(open('entry/tess_eclipse_times.csv')));t=np.array([float(r['predicted_mjd_tdb'])-56999.5 for r in R]);k=np.array([r['eclipse']=='main' for r in R])
E=np.array([float(r['error']) for r in R]);Y={'QLP':np.array([float(r['minutes_late_qlp']) for r in R]),'pixels':np.array([float(r['minutes_late_own_pixels']) for r in R])};Y['mean']=(Y['QLP']+Y['pixels'])/2
def fit(y,p,w=1/E,h=1):
    A=[k*1.,~k*1.,t/1000];
    if p:A+=[f(2*np.pi*m*t/p) for m in range(1,h+1) for f in(np.sin,np.cos)]
    A=np.array(A).T;z=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];return (((y-A@z)*w)**2).sum(),z
if __name__=='__main__':
    PP=1/np.arange(1/900.,1/25.,1/60000.)
    for n,y in Y.items():
        c=np.array([fit(y,p)[0] for p in PP]);print(n,'steady %.1f'%fit(y,None)[0],'points',len(y));o=np.argsort(c);s=[]
        for i in o:
            if all(abs(1/PP[i]-1/PP[j])>1/4000 for j in s):s.append(i)
            if len(s)==14:break
        for i in s:z=fit(y,PP[i])[1];print('   period %.1f chi2 %.1f size %.2f min -> speed if light travel %.1f km/s'%(PP[i],c[i],np.hypot(*z[3:5]),2*np.pi*np.hypot(*z[3:5])*60*299792.458/(PP[i]*86400)))
