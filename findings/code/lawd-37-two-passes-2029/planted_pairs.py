src=open('measure_webb.py').read().split('R=[]')[0]; exec(src)
rng=np.random.default_rng(1); P,_=two(6); d=(P[3]-P[0],P[4]-P[1]); orig=im.copy(); res=[]; sm=nd.gaussian_filter(orig,1.5); bg=nd.median_filter(sm,25); ex=sm-bg; lim=3*1.48*np.median(abs(ex[orig!=0]))
yy,xx=np.mgrid[:im.shape[0],:im.shape[1]]
while len(res)<300:
    X,Y=rng.uniform(x0-90,x0+90),rng.uniform(y0-90,y0+90); xi,yi=int(round(X)),int(round(Y)); q=ex[yi-7:yi+8,xi-7:xi+8]; 
    if np.hypot(X-x0,Y-y0)<12 or q.max()>lim: continue
    sl=(slice(yi-12,yi+13),slice(xi-12,xi+13)); im=orig.copy(); a=(X+P[0]-x0,Y+P[1]-y0); im[sl]+=psf((*a,P[2],fw,be),xx[sl],yy[sl])+psf((a[0]+d[0],a[1]+d[1],P[5],fw,be),xx[sl],yy[sl])
    h=6; q=im[yi-h:yi+h+1,xi-h:xi+h+1]; u,v=xx[yi-h:yi+h+1,xi-h:xi+h+1],yy[yi-h:yi+h+1,xi-h:xi+h+1]
    f=lambda p:(psf((p[0],p[1],p[2],fw,be),u,v)+psf((p[3],p[4],p[5],fw,be),u,v)+p[6]+p[7]*(u-X)+p[8]*(v-Y)-q).ravel()
    s=least_squares(f,[*a,P[2],a[0]+d[0],a[1]+d[1],P[5],np.median(q),0,0]).x; res.append(((s[0]-a[0]),(s[1]-a[1]),s[3]-a[0]-d[0],s[4]-a[1]-d[1]))
res=np.array(res)*abs(np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3.6e6); print('n',len(res),'scatter mas (x,y) A, B',(1.48*np.median(abs(res-np.median(res,0)),0)).round(1),'std',res.std(0).round(1),'bias',np.median(res,0).round(1))
