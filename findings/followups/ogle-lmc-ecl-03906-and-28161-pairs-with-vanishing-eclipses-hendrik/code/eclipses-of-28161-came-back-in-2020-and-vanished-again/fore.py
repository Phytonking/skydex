"""Honest forecast: 108 random starts fitted only to light before 2021.7; the best of them is compared with the light of 2023-2025"""
import numpy as np,tilt as M,tilt2 as U
from multiprocessing import Pool
old=U.yr(M.X)<2021.7; none=np.r_[0,M.P2,.03,.03,1,1e-9,0,0,0,1,0,9,0]
def one(s): q=U.sub((M.start(s+5000),old)); return U.loss(q,old),q
if __name__=='__main__':
    with Pool(9) as p: Z=sorted(p.map(one,range(108),chunksize=1),key=lambda z:z[0])
    print('misfit of the light after 2022: no eclipses %.0f, fit to all light %.0f'%(U.loss(none,~old),U.loss(np.load('d/best.npy'),~old))); seen=[]
    for c,q in Z:
        if any(abs(c-x)<1 for x in seen): continue
        seen.append(c); print('before 2021.7: %.1f | after 2022: %.0f | swing %.2f yr, turn %.1f deg/yr, e %.3f, seasons %s'%(c,U.loss(q,~old),q[11],np.degrees(q[8]),q[6],' '.join('%.1f-%.1f'%s for s in U.seasons(q))))
        if len(seen)==8: break
