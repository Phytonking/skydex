# false-alarm control: same joint fit, same rules, but each star's velocities are shuffled among its own visit times
import sys,json,numpy as np; sys.path[:0]=['lib','wob','hvy','tri']; import importlib.util as U; _s=U.spec_from_file_location('tri_h','tri/h.py'); h=U.module_from_spec(_s); sys.modules['tri_h']=h; _s.loader.exec_module(h)
from concurrent.futures import ProcessPoolExecutor as X
_rv=h.rv
def sh(i):
    R=_rv(i).copy(); p=np.random.default_rng(int(i)%2**32).permutation(len(R)); R[:,1:]=R[p,1:]; return R
h.rv=sh
if __name__=='__main__':
    with X() as x: Q=list(x.map(h.safe,open('tri/fin.txt').read().split(),chunksize=1))
    print('control tried',len(Q),'accepted',sum(q['ok'] for q in Q)); print('reduced chi2 of velocities, real-orbit fit on shuffled data: ',np.round(sorted(q['free']['cz']/(q['nv']-3) for q in Q if 'free' in q),1))
    for q in Q:
        if q['ok']: print(q['id'],q['free']['P'],q['m2f'],q['nv'],q['c0'],q['free']['cz'])
