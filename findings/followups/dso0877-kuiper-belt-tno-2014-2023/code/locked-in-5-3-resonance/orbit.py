"""Orbit fitting to sky positions: REBOUND N-body, JPL DE440 starting conditions, light time, observer on the Earth. Needs rebound, jplephem, astropy, numpy.
Set the DE440 environment variable to de440s.bsp (https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp)."""
import csv, glob, os, re, warnings
import numpy as np, rebound
from astropy.time import Time
from astropy.coordinates import EarthLocation
import astropy.units as u
from astropy.utils import iers
from jplephem.spk import SPK
warnings.filterwarnings("ignore"); iers.conf.auto_download = False
AU = 149597870.7; C = 173.14463267424034; GMS = 0.0002959122082841196
MR = dict(sun=1., mercury=1/6023657.33, venus=1/408523.7187, emb=1/328900.5598, mars=1/3098703.59, jupiter=1/1047.348625, saturn=1/3497.9018, uranus=1/22902.951, neptune=1/19412.2372)
IDX = dict(sun=10, mercury=1, venus=2, emb=3, mars=4, jupiter=5, saturn=6, uranus=7, neptune=8)
SITE = dict(W84=EarthLocation.from_geodetic(-70.80649, -30.16606, 2215), T09=EarthLocation.from_geodetic(-155.47601, 19.82553, 4163), **{"568": EarthLocation.from_geodetic(-155.46876, 19.82525, 4204)},
            X05=EarthLocation.from_geodetic(-70.74942, -30.24464, 2663), **{"W94": EarthLocation.from_geodetic(-70.4032, -24.6272, 2635), "695": EarthLocation.from_geodetic(-111.59997, 31.96339, 2120), "V00": EarthLocation.from_geodetic(-111.6004, 31.9630, 2071), "G96": EarthLocation.from_geodetic(-110.78872, 32.44283, 2789), "V06": EarthLocation.from_geodetic(-110.7317, 32.4165, 2510), "807": EarthLocation.from_geodetic(-70.80649, -30.16606, 2215)})
EPH = None
def eph(f=None):
    global EPH
    if EPH is None: EPH = SPK.open(f or os.environ.get("DE440", "de440s.bsp"))
    return EPH
def body(n, jd): p, v = eph()[0, IDX[n]].compute_and_differentiate(jd); return np.array(p)/AU, np.array(v)/AU
def observer(mjd, sites):
    t = Time(mjd, format="mjd", scale="utc"); jd = t.tdb.jd; e = eph(); p = (np.array(e[0, 3].compute(jd)) + np.array(e[3, 399].compute(jd))).T/AU; g = np.zeros_like(p)
    for s in set(sites) - {None}: k = np.array([q == s for q in sites]); g[k] = SITE[s].get_gcrs(t[k]).cartesian.xyz.to_value(u.au).T
    return jd, p + g
def simulate(states, epoch, times):
    """states (n,6) barycentric ICRF au, au/day at epoch (JD TDB) -> positions (len(times), n, 3), any order of times."""
    times = np.asarray(times); out = np.empty((len(times), len(states), 3))
    for sgn in (1, -1):
        idx = np.where((times >= epoch) if sgn > 0 else (times < epoch))[0]
        if not len(idx): continue
        s = rebound.Simulation(); s.G = GMS; s.t = epoch
        for n, m in MR.items(): p, v = body(n, epoch); s.add(m=m, x=p[0], y=p[1], z=p[2], vx=v[0], vy=v[1], vz=v[2])
        s.N_active = len(MR); n0 = len(MR)
        for q in states: s.add(m=0, x=q[0], y=q[1], z=q[2], vx=q[3], vy=q[4], vz=q[5])
        s.dt = sgn*2.; s.integrator = "ias15"
        for i in idx[np.argsort(sgn*times[idx])]:
            s.integrate(times[i]); out[i] = [(s.particles[j].x, s.particles[j].y, s.particles[j].z) for j in range(n0, n0+len(states))]
    return out
def sky(states, epoch, jd, obs):
    """Astrometric RA, Dec (deg), distance for each state; light time by two-point interpolation."""
    states = np.atleast_2d(states); ut, inv = np.unique(np.round(jd, 9), return_inverse=True)
    h = .5; T = np.concatenate([ut, ut - h]); P = simulate(states, epoch, T); A, B = P[:len(ut)][inv], P[len(ut):][inv]; V = (A - B)/h
    d = A - obs[:, None]
    for _ in range(3): lt = np.linalg.norm(d, axis=2)/C; d = A - V*lt[..., None] - obs[:, None]
    r = np.linalg.norm(d, axis=2); return np.degrees(np.arctan2(d[..., 1], d[..., 0])) % 360, np.degrees(np.arcsin(d[..., 2]/r)), r
def fit(jd, obs, ra, dec, sig, x0, epoch, n=12, keep=None):
    k = np.ones(len(ra), bool) if keep is None else keep; x = np.array(x0, float); cd = np.cos(np.radians(dec)); st = np.r_[np.ones(3)*1e-4, np.ones(3)*1e-7]; last = np.inf
    def res(a, d): return np.concatenate([((a - ra + 180) % 360 - 180)*cd*3600/sig, (d - dec)*3600/sig])
    K = np.concatenate([k, k])
    for it in range(n):
        S = np.vstack([x] + [x + st*(np.arange(6) == j) for j in range(6)]); a, d, _ = sky(S, epoch, jd, obs); r = res(a[:, 0], d[:, 0]); J = np.array([(res(a[:, j+1], d[:, j+1]) - r) for j in range(6)]).T   # in units of st
        c2 = (r[K]**2).sum(); U, w, Vt = np.linalg.svd(J[K], full_matrices=False); dx = -(Vt.T*(1/w))@(U.T@r[K]); x = x + dx*st
        if abs(last - c2) < 1e-4 and it > 1: break
        last = c2
    cov = (Vt.T/w**2)@Vt*np.outer(st, st); a, d, _ = sky(x, epoch, jd, obs); r = res(a[:, 0], d[:, 0]); return x, cov, r, J/st
def elements(x, epoch, helio=False):
    o = np.radians(23.43927944); R = np.array([[1, 0, 0], [0, np.cos(o), np.sin(o)], [0, -np.sin(o), np.cos(o)]])
    if helio: p, v = body("sun", epoch); q = x - np.r_[p, v]; mu = GMS
    else: q = x; mu = GMS*sum(MR.values())
    r, v = R@q[:3], R@q[3:]; rn = np.linalg.norm(r); h = np.cross(r, v); a = 1/(2/rn - v@v/mu); ev = np.cross(v, h)/mu - r/rn; e = np.linalg.norm(ev); inc = np.degrees(np.arccos(h[2]/np.linalg.norm(h)))
    N = np.array([-h[1], h[0], 0]); node = np.arctan2(N[1], N[0]); w = np.arctan2(np.cross(N, ev)@h/np.linalg.norm(h), N@ev); f = np.arctan2(np.cross(ev, r)@h/np.linalg.norm(h), ev@r); E = 2*np.arctan2(np.sqrt(1-e)*np.sin(f/2), np.sqrt(1+e)*np.cos(f/2)) if e < 1 else np.nan
    return dict(a=a, e=e, i=inc, node=np.degrees(node) % 360, peri=np.degrees(w) % 360, M=np.degrees(E - e*np.sin(E)) % 360, q=a*(1-e), Q=a*(1+e))
def from_elements(a, e, i, node, peri, M, epoch, helio=True):
    i, node, peri, M = map(np.radians, (i, node, peri, M)); E = M
    for _ in range(60): E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    mu = GMS if helio else GMS*sum(MR.values()); n = np.sqrt(mu/a**3); P = np.array([np.cos(peri)*np.cos(node) - np.sin(peri)*np.sin(node)*np.cos(i), np.cos(peri)*np.sin(node) + np.sin(peri)*np.cos(node)*np.cos(i), np.sin(peri)*np.sin(i)]); Q = np.array([-np.sin(peri)*np.cos(node) - np.cos(peri)*np.sin(node)*np.cos(i), -np.sin(peri)*np.sin(node) + np.cos(peri)*np.cos(node)*np.cos(i), np.cos(peri)*np.sin(i)])
    b = np.sqrt(1 - e*e); r = a*((np.cos(E) - e)*P + b*np.sin(E)*Q); v = a*n/(1 - e*np.cos(E))*(-np.sin(E)*P + b*np.cos(E)*Q); o = np.radians(23.43927944); R = np.array([[1, 0, 0], [0, np.cos(o), -np.sin(o)], [0, np.sin(o), np.cos(o)]]); x = np.r_[R@r, R@v]
    if helio: p, vv = body("sun", epoch); x = x + np.r_[p, vv]
    return x
def load(name, root):
    """The finding's own positions, from the file sent to the Minor Planet Center: [(mjd, ra, dec, sigma_arcsec, site, label)], in time order."""
    L = []; hdr = None; I = lambda t: Time(t, format="isot", scale="utc").mjd
    for l in open(max(glob.glob(f"{root}/{name}-*/*submit.psv"), key=os.path.getsize)):     # where there are two versions, the longer one also has the Bok positions
        c = [q.strip() for q in l.split("|")]
        if c[0] == "trkSub": hdr = c
        elif hdr and len(c) > 5: r = dict(zip(hdr, c)); L.append((I(r["obsTime"].rstrip("Z")), float(r["ra"]), float(r["dec"]), (float(r["rmsRA"]) + float(r["rmsDec"]))/2, r["stn"], r["remarks"]))
    return sorted(L)
