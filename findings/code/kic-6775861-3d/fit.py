"""Transit fit to the light curve of KIC 6775861 (numpy only, about a minute): python3 fit.py -> fit.json
Model: small dark disc in front of a limb-darkened star (0.4, 0.3), averaged over the 29.4-minute exposure; round orbit; star 0.47 +- 0.05 Suns wide, mass in Suns equal to its width. The light is multiplied by 1/0.987 because FAKE dips put into the images came back 1.3% too shallow."""
import csv, glob, json, numpy as np
P0, T00, X, RS, ES = 3.3003845, 170.509253, .0204342, .469, .05
R = np.array([[float(r[k]) for k in ('time_bjd_minus_2454833', 'change', 'error')] for f in sorted(glob.glob('light_curve_*.csv')) for r in csv.DictReader(open(f))]); t, y, e = R.T
k = abs((t-T00+P0/2) % P0-P0/2) < 5/24; t, y, e = t[k], y[k]/.987, e[k]; k = abs(y) < 6*e; t, y, e = t[k], y[k], e[k]
def model(P, T, k, b, r):
    a = 4.2083*r**(1/3)*P**(2/3)/r; f = np.zeros(len(t)); n = 7
    for u in (np.arange(n)-(n-1)/2)/n*X:
        ph = 2*np.pi*((t+u-T)/P); z = np.sqrt((np.sin(ph)*a)**2+(b*np.cos(ph))**2); mu = np.sqrt(np.clip(1-np.minimum(z, 1)**2, 0, 1)); f += k*k*(1-.4*(1-mu)-.3*(1-mu)**2)/(1-.4/3-.3/6)*np.clip((1+k-z)/(2*k), 0, 1)
    return -f/n, a
def lp(p):
    P, T, k, b, r, c = p
    if not (0 < k < .5 and 0 <= b < 1+k and .2 < r < .9): return -1e99
    m = model(P, T, k, b, r)[0]; return -.5*(((y-m-c)/e)**2).sum()-.5*((r-RS)/ES)**2
if __name__ == '__main__':
    out = []; best = (-1e99, None)
    for s in range(3):
        g = np.random.default_rng(s); p = np.array([P0, T00, .058, .3+.2*s, RS, 0.]); w = np.array([3e-5, .006, .003, .15, .05, 1e-4]); l = lp(p); C = []; acc = 0
        for i in range(9000):
            d = w*g.normal(size=6)*.55 if i < 2500 else g.multivariate_normal(np.zeros(6), V)
            n = p+d; n[3] = abs(n[3]); m = lp(n)
            if np.log(g.random()) < m-l: p, l = n, m; acc += i >= 2500
            C.append(p.copy())
            if l > best[0]: best = (l, p.copy())
            if i == 2499: V = np.cov(np.array(C[700:]).T)*2.38**2/6+np.diag((w*1e-3)**2)
        out.append(np.array(C[3500:])); print('chain', s, 'accepted', round(acc/6500, 2), flush=True)
    A = np.concatenate(out); P, T, k, b, r = A[:, :5].T; a = 4.2083*r**(1/3)*P**(2/3)/r; dur = P/np.pi*24*np.arcsin(np.sqrt(np.clip((1+k)**2-b**2, 0, None))/a)
    q = lambda x, n: [round(float(v), n) for v in np.quantile(x, (.5, .16, .84))]; teff = 3600.
    o = dict(period=q(P, 6), mid=q(T+2454833, 4), mid_bjd_centre=None, ratio=q(k, 4), planet_earth_radii=q(109.1*k*r, 2), impact=q(b, 2), hours=q(dur, 2), distance_au=q(a*r*.00465, 4), light_earths=q((r*(teff/5772)**2/(a*r*.00465))**2, 0), chi2=round(float(-2*best[0]), 1), points=len(t), best=[round(float(v), 6) for v in best[1]], between_chains=round(float(np.std([c[:, 2].mean() for c in out])/A[:, 2].std()), 3))
    n = np.round((np.average(t)-o['mid'][0]+2454833)/o['period'][0]); o['mid_bjd_centre'] = q(T+2454833+n*P, 4); o['covers_ppm'] = round(float(-1e6*model(*best[1][:5])[0].min())); json.dump(o, open('fit.json', 'w'), indent=1); print(json.dumps(o, indent=1))
