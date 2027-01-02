import os, sys, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from orbit import *
# starting orbits: elements in each page's orbit viewer, or its table (a, e, i, node, peri, M, epoch JD)
PAGE = {"dso0616": (52.8584, .16324, 20.5638, 357.1624, 344.388, 8.61818, 2457960.5), "dso0877": (42.3248, .15191, 7.3521, 181.9291, 224.04, 69.98094, 2456738.5),
        "dso0229": (91.006, .56632, 43.0496, 120.0497, 27.425, 1.2226, 2454972.7939037504), "dso0235": (105.5967, .69593, 95.7436, 183.44, 3.388, 3.8273, 2456395.797823889)}
CACHE = "cache"
def setup(c): global CACHE; CACHE = os.path.abspath(c); os.makedirs(CACHE, exist_ok=True); os.environ["DE440"] = get("https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp", "de440s.bsp")
def get(url, f):
    f = os.path.join(CACHE, f)
    if not os.path.exists(f): urllib.request.urlretrieve(url, f + ".part"); os.rename(f + ".part", f)
    return f
def find_root(p=None):
    if p: return p
    r = H
    while not os.path.isdir(os.path.join(r, "findings", "code")): r = os.path.dirname(r)
    return os.path.join(r, "findings", "code")
def arrays(obs_): return [np.array([o[k] for o in obs_]) for k in range(4)]
def nights(m): return np.array([np.where(np.abs(m - t) < .5)[0][0] for t in m])
def first_fit(name, obs_):
    """Least squares from the page's elements; tries them as heliocentric and as barycentric and keeps the better fit."""
    ep = PAGE[name][6]; m, ra, de, sg = arrays(obs_); jd, ob = observer(m, [o[4] for o in obs_]); best = None
    for h in (True, False):
        x, c, r, J = fit(jd, ob, ra, de, sg, from_elements(*PAGE[name][:6], ep, helio=h), ep, n=25); q = float((r**2).sum())
        if np.isfinite(q) and (best is None or q < best["chi2"]): best = dict(x=x, cov=c, r=r, chi2=q, ep=ep, jd=jd, ob=ob)
    return best
