"""Forward integration with the Sun (plus terrestrial planets' mass) and four giant planets; best orbit + 40 clones from the covariance.
usage: dyn.py NAME orbits.pkl out.npz Myr [first last]   (first, last: run only these orbits, so that the work can be shared between cores)"""
import os, sys, time, pickle, numpy as np, rebound; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orbit import *
name, F, out = sys.argv[1], pickle.load(open(sys.argv[2], "rb")), sys.argv[3]; T = float(sys.argv[4]) if len(sys.argv) > 4 else 10.; v = F
for k_ in name.split("/"): v = v[k_]
X = v["X"] if "X" in v else np.vstack([v["x"], np.random.default_rng(11).multivariate_normal(v["x"], v["cov"], 40)]); ep = v["ep"]
if len(sys.argv) > 6: X = X[int(sys.argv[5]):int(sys.argv[6])]
o = np.radians(23.43927944); R = np.array([[1, 0, 0], [0, np.cos(o), np.sin(o)], [0, -np.sin(o), np.cos(o)]])
s = rebound.Simulation(); s.G = GMS; inner = ("sun", "mercury", "venus", "emb", "mars"); m = np.array([MR[n] for n in inner]); pv = [body(n, ep) for n in inner]
def add(m_, p, q): p, q = R@p, R@q; s.add(m=m_, x=p[0], y=p[1], z=p[2], vx=q[0], vy=q[1], vz=q[2])
add(m.sum(), sum(a*b[0] for a, b in zip(m, pv))/m.sum(), sum(a*b[1] for a, b in zip(m, pv))/m.sum())
for n in ("jupiter", "saturn", "uranus", "neptune"): add(MR[n], *body(n, ep))
s.N_active = 5
for x in X: add(0, x[:3], x[3:])
s.move_to_com(); s.integrator = os.environ.get("INT", "mercurius"); SG = -1 if os.environ.get("BACK") else 1; s.dt = SG*float(os.environ.get("DT", 180))
if os.environ.get("INT") == "whfast": s.integrator.safe_mode = 0
Y = float(os.environ.get("STEP", 500)); n = int(round(T*1e6/Y)); t = SG*np.arange(n + 1)*Y*365.25; E = np.empty((n + 1, len(X), 6), np.float32); N = np.empty((n + 1, 2))
for k, tt in enumerate(t):
    s.integrate(tt, exact_finish_time=0); c = s.com(); q = s.particles[4].orbit(primary=c); N[k] = q.l, q.pomega; 
    for j in range(len(X)):
        q = s.particles[5 + j].orbit(primary=c); E[k, j] = q.a, q.e, q.inc, q.l, q.pomega, q.omega
np.savez_compressed(out, t=t/365.25, E=E, N=N); print(name, "done")
