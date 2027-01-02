import numpy as np,math
def gap(r,d):
    dx=np.array([float(r['ra_diff'])*3.6e6*math.cos(math.radians(float(r['dec_primary']))),float(r['dec_diff'])*3.6e6]); s=float(r['separation'])
    if abs(np.hypot(*dx)/s-1)>.1: dx=np.array([float(r['ra_diff']),float(r['dec_diff'])])*3.6e6
    return np.sin(d['psi'])*dx[0]+np.cos(d['psi'])*dx[1],dx/np.hypot(*dx),s
