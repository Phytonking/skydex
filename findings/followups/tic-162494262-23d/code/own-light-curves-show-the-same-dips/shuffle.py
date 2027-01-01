"""Blind search in copies with every sector shifted at random"""
import numpy as np
from multiprocessing import Pool
from blind import shuffled
if __name__=='__main__':
    with Pool(7) as p: N=np.array(p.map(shuffled,range(180),chunksize=5))
    print('180 copies with every sector shifted at random: median %.1f, highest %.1f'%(np.median(N),N.max()))
