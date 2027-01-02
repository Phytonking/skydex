"""2014 WV625 seen from above the plane of the planets: the orbit listed from five days, and the orbit now.   python3 figure.py OUT.webp   (numpy, matplotlib, Pillow)"""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "orbit.json")))


def place(a, e, i, node, peri, M=None):
    """ecliptic x, y of the whole orbit, or of one place on it (mean anomaly M)"""
    i, node, peri = np.radians([i, node, peri])
    u = np.linspace(0, 2 * np.pi, 720)
    if M is not None:
        M = u = np.radians(M)
        for _ in range(100):
            u = u - (u - e * np.sin(u) - M) / (1 - e * np.cos(u))
    x, y = a * (np.cos(u) - e), a * np.sqrt(1 - e * e) * np.sin(u)
    c, s = np.cos, np.sin
    return (x * (c(node) * c(peri) - s(node) * s(peri) * c(i)) - y * (c(node) * s(peri) + s(node) * c(peri) * c(i)),
            x * (s(node) * c(peri) + c(node) * s(peri) * c(i)) - y * (s(node) * s(peri) - c(node) * c(peri) * c(i)))


KEYS = ("a", "e", "i", "node", "peri")
now = [J["elements"][k]["value"] for k in KEYS]
listed = [J["listed_by_MPC"][k] for k in KEYS]
P = {k: v["xyz_au"] for k, v in J["places_from_the_Sun"].items()}
# check: the drawn orbits pass through the integrated places (the Sun is up to 0.01 au from the centre of mass)
for orbit, p in ((now, P["now_2014"]), (now, P["now_2027"]), (listed, P["listed_2014"]), (listed, P["listed_2027"])):
    x, y = place(*orbit)
    assert np.hypot(x - p[0], y - p[1]).min() < 0.3, p

BLUE, ORANGE, GREY = "#2a78d6", "#d2571f", "#77746a"
plt.rcParams.update({"font.family": ["Helvetica Neue", "DejaVu Sans"], "font.size": 14, "text.color": "#1f1e1b"})
fig, ax = plt.subplots(figsize=(9, 8.4))
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(30.07 * np.cos(t), 30.07 * np.sin(t), c="#b5b2a8", lw=1.5)
ax.plot(0, 0, "o", c="#e0a800", ms=11)
ax.plot(*place(*listed), c=ORANGE, lw=2.2, ls=(0, (6, 4)))
ax.plot(*place(*now), c=BLUE, lw=3)
ax.plot([0, P["now_2014"][0]], [0, P["now_2014"][1]], c="#c9c6bc", lw=1, zorder=0)
ax.plot(*P["listed_2014"][:2], "o", c=ORANGE, ms=10, mec="white", mew=1.5, zorder=5)
ax.plot(*P["now_2014"][:2], "o", c=BLUE, ms=11, mec="white", mew=1.5, zorder=5)
note = lambda s, p, d, c, **k: ax.annotate(s, p, d, textcoords="offset points", color=c, **k)
note("Sun", (0, 0), (10, -5), "#1f1e1b")
note("Neptune", (0, -30.07), (0, 7), GREY, ha="center")
note("orbit now, from 8 years\nout to 54.5 au", (-2, 53), (0, 8), BLUE, ha="center")
note("listed orbit, from 5 days\nout to 143 au", (62, -62), (0, 0), ORANGE, ha="center")
note("real place in\nNovember 2014", P["now_2014"][:2], (-12, 6), BLUE, ha="right", fontsize=12.5)
note("place on the\nlisted orbit", P["listed_2014"][:2], (29, -20), ORANGE, fontsize=12.5)
ax.plot([-60, -10], [-108, -108], c=GREY, lw=2)
note("50 au", (-35, -108), (0, 6), GREY, ha="center")
ax.set_xlim(-68, 122)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig(sys.argv[1], dpi=110, pil_kwargs=dict(quality=85))
print(os.path.getsize(sys.argv[1]) // 1000, "KB", ax.get_xlim(), ax.get_ylim())
