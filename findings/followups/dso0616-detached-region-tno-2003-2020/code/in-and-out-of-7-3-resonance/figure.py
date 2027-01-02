"""Figure and chart table from the output of audit.py. Usage: python3 figure.py NAME --cache DIR --out DIR"""
import argparse, json, csv, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); A = ap.parse_args(); n = A.name
R = json.load(open(f"{A.out}/results.json")); z = np.load(f"{A.cache}/{n}_plot.npz"); B, O, G = "#1f5fa8", "#c8501e", "#8a8a8a"; NM = n.upper(); p, q = map(int, R["forward_10Myr"]["main"]["resonance"].split(":"))
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "legend.frameon": False, "legend.fontsize": 7.5})
T = z["main_t"]/1e6; ang = lambda k: np.degrees((p*z[k + "_E"][..., 3].astype(float) - q*z[k + "_N"][:, None, 0] - (p - q)*z[k + "_E"][..., 4]) % (2*np.pi))
def sma(k): a = z[k + "_E"][..., 0].astype(float); return np.where(a > 0, a, np.nan)
def table(rows, head):
    with open(f"{A.out}/chart.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(head); w.writerows(rows)
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9), layout="constrained"); leg = dict(loc="upper center", bbox_to_anchor=(.5, -.2), ncols=2, handletextpad=.3, columnspacing=1)
m = sma("main"); da = list(z["da"])
if n == "dso0616":
    ph = ang("main")[:, 0]; k = T <= 5; mv = sma("moved"); s = k & (np.arange(len(T)) % 4 == 0); ax[0].plot(T[s], ph[s], ".", ms=1.3, color=B); ax[0].set(ylim=(0, 360), yticks=range(0, 361, 90), xlim=(0, 5), xlabel="Million years from now", ylabel="7:3 angle (degrees)", title="a  Locked now, then free, then locked again"); ax[0].plot([], [], "o", ms=4, color=B, label=f"{NM}, best orbit"); ax[0].legend(**leg)
    ax[1].plot(T[k], m[k, 0], lw=.6, color=B); ax[1].plot([], [], color=B, label=f"{NM}, best orbit"); ax[1].plot(T[k], mv[k][:, [da.index(-.2), da.index(.2)]], lw=.6, color=O); ax[1].plot([], [], color=O, label="Same orbit moved by 0.2 au"); ax[1].axhline(52.90, color="k", lw=.7, ls=":"); ax[1].set(xlim=(0, 5), xlabel="Million years from now", ylabel="Semi-major axis (au)", title="b  The orbit's size swings widely while locked"); ax[1].legend(**{**leg, "handlelength": 1.2})
    s2 = k & (np.arange(len(T)) % 20 == 0); table([[round(float(t_), 3), round(float(u), 4), round(float(v), 4)] for t_, u, v in zip(T[s2], m[s2, 0], mv[s2, da.index(.2)])], ["million_years", "object_au", "moved_au"])
elif n in ("dso0229", "dso0235"):
    L = np.load(f"{A.cache}/{n}_longplot.npz"); t, a, q = L["t"], L["a"], L["q"]; s = slice(None, None, 10); V = a.shape[1] - 1; lim = {"dso0229": (70, 130), "dso0235": (60, 400)}[n]
    for k, (y, lab, ttl) in enumerate(((a, "Semi-major axis (au)", "a  The size of the orbit"), (q, "Closest point to the Sun (au)", "b  The closest point to the Sun"))):
        ax[k].plot(t[s], y[s][:, 1:], lw=.5, color=G, alpha=.7); ax[k].plot([], [], color=G, label=f"{V} variations"); ax[k].plot(t[s], y[s, 0], lw=1.2, color=B, label=f"{NM}, best orbit"); ax[k].set(xlim=(0, t[-1]), xlabel="Million years from now", ylabel=lab, title=ttl); ax[k].legend(**{**leg, "handlelength": 1.2})
    if n == "dso0235": ax[0].set_yscale("log"); ax[0].set_yticks([50, 100, 200, 500], ["50", "100", "200", "500"]); ax[0].minorticks_off()
    ax[1].axhline(30.07, color="k", lw=.7, ls=":"); ax[1].text(t[-1]*.99, 30.07, "Neptune", ha="right", va="bottom", fontsize=7)
    s2 = slice(None, None, 50); med = np.nanmedian(a, 1); table([[round(float(u), 2), round(float(b), 2), round(float(c), 2)] for u, b, c in zip(t[s2], a[s2, 0], med[s2]) if np.isfinite(b)], ["million_years", "best_au", "median_au"])
else:
    ph, pm = ang("main"), ang("moved"); mv = sma("moved"); s = slice(None, None, 25); H = R["forward_10Myr"]; free = [k for k, d in enumerate(H["moved"]) if d["share_of_time_locked"] < .5]; j = [k for k in free if da[k] > 0][0]; lock = H["main"]["n_locked_whole_run"]
    ax[0].plot(T[s], pm[s, j], ".", ms=2.5, color=O, alpha=.5, label=f"Same orbit moved out by {da[j]:g} au"); ax[0].plot(T[s], ph[s, 0], ".", ms=2.5, color=B, label=f"{NM}, best orbit"); ax[0].set(ylim=(0, 360), yticks=range(0, 361, 90), xlim=(0, 10), xlabel="Million years from now", ylabel=f"{p}:{q} angle (degrees)", title=f"a  {NM} " + ("stays locked to Neptune" if lock > 38 else f"and the {p}:{q} resonance")); ax[0].legend(markerscale=3, **leg)
    s = slice(None, None, 20); g = [k for k in free if k != j and abs(da[k]) <= 1]; ax[1].plot(T[s], mv[s][:, g], lw=.5, color=G); ax[1].plot([], [], color=G, label="Other moved orbits"); ax[1].plot(T[s], mv[s, j], lw=.7, color=O); ax[1].plot(T[s], m[s], lw=.7, color=B); ax[1].plot([], [], color=B, label=f"{NM}, all 41 orbits")
    ax[1].set(xlim=(0, 10), xlabel="Million years from now", ylabel="Semi-major axis (au)", title="b  The size of the orbit"); ax[1].legend(**{**leg, "handlelength": 1.2})
    s2 = slice(None, None, 40); table([[round(float(t_), 3), round(float(u), 1), round(float(v), 1)] for t_, u, v in zip(T[s2], ph[s2, 0], pm[s2, j])], ["million_years", "object_deg", "moved_deg"])
fig.savefig(f"{A.out}/figure.png", dpi=220); plt.close(fig)
