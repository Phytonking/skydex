"""Gaia DR4 brightness during eclipses 2014-2020 against the finding's model (each draw with its own clock, delays and tilt), and the same with the tilt frozen at today's value. Also the model's eclipse times in 2006-2008 against SuperWASP."""
import csv,numpy as np
from mod import F,X,at,PIN,TREF
E=F.pd.read_csv('entry/tic152825734_posterior_draws.csv');P0=E.period_in_d_conditional.to_numpy();TT=E.t0_btjd_conditional.to_numpy();SO=E.secondary_offset_d_conditional.to_numpy()
def depth(x,c,ph,sec,share):
    """light lost at phase distance ph from the middle; share = third star's share of the light"""
    a=(F.GM_SUN*np.exp(x[6])*(PIN/2/np.pi)**2)**(1/3)*F.RSUN_AU;ra,rb=np.exp(x[15]),np.exp(x[16]);la,lb=ra**2,np.exp(x[17])*rb**2;d=a*np.hypot(np.sin(2*np.pi*ph),c*np.cos(2*np.pi*ph))
    return (1-share)*(lb/(la+lb)*F.blocked_fraction(d,rb,ra) if sec else la/(la+lb)*F.blocked_fraction(d,ra,rb))
if __name__=='__main__':
    R=[]
    for r in csv.DictReader(open('d/tic.EPOCH_PHOTOMETRY')):
        try:R.append((float(r['g_obs_time'])-1802.5,float(r['g_flux']),float(r['g_flux_error'])))
        except ValueError:pass
    R=np.array(R);p=((R[:,0]-3233.424612)/1.0842053+.25)%1-.25;out=(abs(p)>.045)&(abs(p-.5)>.045);L=np.median(R[out,1]);print('visits',len(R),'out of eclipse',out.sum(),'level scatter %.2f%%'%(100*R[out,1].std()/L))
    # slow changes: level from the out-of-eclipse visits within 120 days
    ii=range(0,len(X),8);tot=[[],[]];res=[]
    for t,f,e in R[~out]:
        k=out&(abs(R[:,0]-t)<120);l=np.median(R[k,1]) if k.sum()>=3 else L;obs=1-f/l;m=[];z=[]
        for i in ii:
            n=round((t-TT[i])/P0[i]*2);sec=bool(n%2);mid=TT[i]+n*P0[i]/2+(SO[i] if sec else 0);D,_,_,c=at(i,[t]);c26=at(i,[4230.])[3][0];ph=(t-mid-D[0])/P0[i];m.append(depth(X[i],c[0],ph,sec,X[i][9]));z.append(depth(X[i],c26,ph,sec,X[i][9]))
        m,z=np.array(m),np.array(z);res.append((t,obs,np.median(m),m.std(),np.median(z),z.std()));print('%.3f (%.1f) %s measured %.4f  model %.4f +- %.4f  tilt of 2026 %.4f +- %.4f'%(t,2014.94+t/365.25,'B' if sec else 'A',obs,np.median(m),m.std(),np.median(z),z.std()))
    r=np.array(res);g=r[:,4]>.02;s=R[out,1].std()/L
    for nm,a in(('growing (the finding)',2),('tilt frozen at 2026',4)):d=r[g,1]-r[g,a];print(nm,'visits',g.sum(),'mean difference %+.4f, rms %.4f, misfit %.1f with %.4f added'%(d.mean(),(d**2).mean()**.5,(d**2/(s*s+r[g,a+1]**2)).sum(),s))
    # old times
    w=np.load('d/w.npz');t=w['t'][np.isfinite(w['R'][0])];q=((t-3233.424612)/1.0842053+.25)%1-.25;k=(abs(q)<.03)|(abs(q-.5)<.03);ts=np.unique(np.round(t[k]/5)*5)
    sh=[]
    for i in range(0,len(X),8):
        n=np.round((ts-TT[i])/P0[i]);mid=TT[i]+n*P0[i]+at(i,ts)[0];sh.append(np.mean(((mid-3233.424612)/1.0842053+.5)%1-.5)*1.0842053*1440)
    sh=np.array(sh);print('model: eclipses in 2006-2008 off the straight clock by %+.1f min (%.1f to %.1f); delays there'%tuple(np.percentile(sh,[50,16,84])),'by family',{u:round(float(np.median(sh[E.branch.to_numpy()[::8]==u])),1) for u in F.BRANCHES},'95%% range %.1f to %.1f'%tuple(np.percentile(sh,[2.5,97.5])))
