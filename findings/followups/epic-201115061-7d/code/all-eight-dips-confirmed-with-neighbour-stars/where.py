"""Where in the stamp is the light lost? Fit: same joint fit, pixel by pixel. Roll: each exposure in a dip minus the mean of those 12 exposures (5.9 h, one thruster cycle) before and after.
Errors: the same numbers at 230 other phases, with a dip of 1100 ppm planted on the star itself."""
from fit import *
R=3.2
def run(n,lab,sett):
    k=load(n,102); t=k['t']; tot=np.median(k['F'],0); ny,nx=tot.shape; yy,xx=np.mgrid[:ny,:nx]; a=ap(k,2.3); cy,cx=(tot*a*yy).sum()/(tot*a).sum(),(tot*a*xx).sum()/(tot*a).sum(); m=np.hypot(yy-cy,xx-cx)<R
    gy,gx=np.gradient(tot); M=np.stack([tot,gx,gy],-1)[m]; W=1/np.sqrt(tot[m].clip(0)+60); V=np.linalg.inv((M*W[:,None]).T@(M*W[:,None])); sol=lambda d:V@((M*W[:,None]).T@(d*W))   # uses the current W and V
    ix=np.searchsorted(k['cad'],B['102_cad'])
    res=[]
    for name in ('fit','fit, pixels weighted by their own scatter','roll'):
        if name!='roll':
            s=Star(n,102,2.,**sett); pre=[]
            for (tt,f,A,ok),Q in zip(s.seg,s.Q): i=np.searchsorted(t,tt[ok]); Y=k['F'][i][:,m]; pre.append((tt[ok],Q,Y-Q@(Q.T@Y)))
            if name!='fit': W=1/np.sqrt(sum((Y**2).sum(0) for _,_,Y in pre)/sum(len(Y) for _,_,Y in pre)); V=np.linalg.inv((M*W[:,None]).T@(M*W[:,None]))
            def lost(ep):
                N=D=0
                for (tt,Q,Y) in pre: d=sum(dip(tt,x) for x in ep); d=d-Q@(Q.T@d); N=N+d@Y; D+=d@d
                return N/D
        else:
            good=(k['q']&BADQ)==0; c=k['cad']; F=k['F'][:,m]; pos={int(v):i for i,v in enumerate(c) if good[i]}
            z=np.full((len(t),m.sum()),np.nan)
            for v,i in pos.items():
                if v-12 in pos and v+12 in pos: z[i]=(F[pos[v-12]]+F[pos[v+12]])/2-F[i]
            bright=np.nansum(z,1)/tot[m].sum(); z[abs(bright)>.01]=np.nan
            def lost(ep): q=np.concatenate([z[abs(t-x)<DUR/2-.01] for x in ep]); return np.nanmean(q,0)
        if name=='roll': W=1/np.sqrt(tot[m].clip(0)+60); V=np.linalg.inv((M*W[:,None]).T@(M*W[:,None]))
        real=sol(lost(EPH)); ph=np.linspace(.2,P-.2,230); O=[]
        for h in ph: c=sol(lost(EPH+h)+1.1e-3*tot[m]); O.append((c[0],-c[1]/1.1e-3,-c[2]/1.1e-3))
        O=np.array(O); r=np.array([real[0],-real[1]/1.1e-3,-real[2]/1.1e-3]); C=np.cov(O[:,1:].T); u=r[1:]-np.median(O[:,1:],0); chi=u@np.linalg.inv(C)@u; frac=np.mean([((o-np.median(O[:,1:],0))@np.linalg.inv(C)@(o-np.median(O[:,1:],0)))>=chi for o in O[:,1:]])
        print(lab,name,'depth %.0f ppm (planted 1100: %.0f +- %.0f) | off the star x %.2f y %.2f pixels (planted: %.2f +- %.2f, %.2f +- %.2f) | share of planted dips as far off: %.0f%%'%(r[0]*1e6,np.median(O[:,0])*1e6,O[:,0].std()*1e6,r[1],r[2],np.median(O[:,1]),O[:,1].std(),np.median(O[:,2]),O[:,2].std(),100*frac))
if __name__=='__main__':
    for npc,deg in ((3,3),(6,3),(0,3),(3,5)): run(ME,f'shared {npc} power {deg}',dict(npc=npc,deg=deg))
