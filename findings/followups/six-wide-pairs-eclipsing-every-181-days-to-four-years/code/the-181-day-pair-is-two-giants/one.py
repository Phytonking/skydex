from boot import *
v1,v2=l0[0]*G0,-l0[1]*G0;_,T=solve(v1,v2,l0[2]);M=((1-l0[2])*ph(v1)+l0[2]*ph(v2))*T;c=(W[:,None]*abs(F0-M)**2).sum(1)/s2/len(kk);r=pd.read_csv('d/a.EPOCH_PARAMETERS_RVS_SINGLE')
for i in np.argsort(-c):
    s_=np.ones(len(t));s_[i]=0;x=fitall(G0,x0=(26,36,.53),sel=s_).x;print('%.1f ph %.3f snr %.1f chi %.2f G %.2f | without: %.1f %.1f %.2f'%(t[i],((t[i]-1324.7)/180.98)%1,W[i]**.5,c[i],G0[i],*x))
