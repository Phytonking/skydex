"""Recompute every headline number of the page from the attached tables (Python 3 standard library only).
usage: python3 verify.py <folder with the attachments> [<page .md>]
Without a page it prints the facts. With a page it also checks that every fact stands in the page where the template puts it."""
import csv, json, math, re, statistics as st, sys
from datetime import datetime
from pathlib import Path

D = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent)
rows = lambda f: list(csv.DictReader(open(D / f, encoding="utf8")))
OK = []


def check(name, good, got=""):
    OK.append(bool(good)); print("PASS" if good else "FAIL", name, got)


def betainc(a, b, x):  # regularised incomplete beta function (continued fraction)
    if x <= 0 or x >= 1: return float(x >= 1)
    if x > (a + 1) / (a + b + 2): return 1 - betainc(b, a, 1 - x)
    f = c = 1.0; d = 1 - (a + b) * x / (a + 1); d = 1 / d; f = d
    for m in range(1, 300):
        for n in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)), -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1 / (1 + n * d); c = 1 + n / c; f *= c * d
        if abs(c * d - 1) < 1e-12: break
    return f * math.exp(a * math.log(x) + b * math.log(1 - x) + math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)) / a


def quant(a, b, p):
    lo, hi = 0.0, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if betainc(a, b, m) < p else (lo, m)
    return lo


def wmean(L):
    w = [1 / e ** 2 for _, e in L]; return sum(a * f for a, (f, _) in zip(w, L)) / sum(w), sum(w) ** -0.5


def rule(f2, e2, f4, e4, f3, e3, U):
    k = (3.565 - 2.762) / (4.402 - 2.762); p = (1 - k) * f2 + k * f4; ep = math.hypot((1 - k) * e2, k * e4); s = (p - f3) / math.hypot(ep, e3)
    return p, ep, s, s >= U["fire_min_sigma"] and f3 + U["fire_ratio_sigma"] * e3 < U["fire_max_ratio"] * min(f2, f4)


def facts():
    U = json.load(open(D / "RULES.json")); F = {}; T = rows("tested.csv"); num = lambda r, *k: [float(r[x]) for x in k]; ab = lambda f: 31.4 - 2.5 * math.log10(f)
    K = ("f277", "e277", "f444", "e444", "f356", "e356"); fired = []
    for r in T:
        p, ep, s, hit = rule(*num(r, *K), U)
        if hit: fired.append(r["name"])
        if (r["status"] == "FADED") != hit: fired.append("MISMATCH " + r["name"])
    check("the rule, applied again to all tested targets, gives exactly one faded source", fired == ["C25-62770"], fired)
    o = next(r for r in T if r["name"] == "C25-62770"); p, ep, s, _ = rule(*num(o, *K), U); f3, e3 = num(o, "f356", "e356"); lo, hi = 1.0, p / f3
    for _ in range(60): mid = (lo + hi) / 2; lo, hi = (mid, hi) if (p - mid * f3) / math.hypot(ep, mid * e3) > 2 else (lo, mid)  # largest factor excluded at 2 sigma, errors of both years
    check("the drop is larger than the factor on the page at 2 sigma, both errors counted", abs((p - lo * f3) / math.hypot(ep, lo * e3) - 2) < 1e-6, f"{lo:.2f}")
    F.update({k: f"{float(o[k]):.0f}" for k in K}); F.update(pred=f"{p:.0f}", epred=f"{ep:.0f}", sigma=f"{s:.1f}", factor=f"{lo:.1f}", ab277=f"{ab(float(o['f277'])):.1f}", ab444=f"{ab(float(o['f444'])):.1f}", ratio=f"{float(o['f356']) / p:.2f}")
    F["years"] = f"{(datetime.fromisoformat(o['second']) - datetime.fromisoformat(o['first'])).days / 365.25:.1f}"
    for lab, cl in (("main", "ABN"), ("d", "D"), ("c", "C")):
        S = [r for r in T if r["cls"] in cl]; n = sum(float(r["recall"]) for r in S); k = sum(r["status"] == "FADED" for r in S); F[lab + "_n"] = str(len(S)); F[lab + "_k"] = str(k); F[lab + "_eff"] = f"{n:.0f}"
        if k: F[lab + "_rate"] = f"{100 * k / n:.1f}"; F[lab + "_lo"] = f"{100 * quant(k, n - k + 1, .025):.2f}"; F[lab + "_hi"] = f"{100 * quant(k + 1, n - k, .975):.1f}"
        else: F[lab + "_hi"] = f"{100 * quant(1, n, .95):.1f}"
    BL = {}; [BL.setdefault(r["name"], []).append((float(r["f356"]), float(r["e356"]))) for r in rows("blanks.csv")]
    def caught(r, left): v = num(r, *K[:4]); p = rule(*v, 0, 1, U)[0]; L = BL[r["name"]]; return sum(rule(*v, f + left * p, e, U)[3] for f, e in L) / len(L)
    check("share of complete fades the rule catches, recomputed from the blank places", all(abs(caught(r, 0) - float(r["recall"])) < .051 for r in T), f"largest difference {max(abs(caught(r, 0) - float(r['recall'])) for r in T):.2f}")
    for lab, cl in (("main", "ABN"), ("d", "D"), ("c", "C")):
        S = [r for r in T if r["cls"] in cl]; e = [sum(caught(r, q) for r in S) for q in (0, .2, .4)]; F[lab + "_eff20"] = f"{e[1]:.0f}"; F[lab + "_eff40"] = f"{e[2]:.0f}"; F[lab + "_hi20"] = f"{100 * quant(1, e[1], .95):.0f}"; check(f"group {cl}: the effective number at no light left is the one in the table", abs(e[0] - sum(float(r["recall"]) for r in S)) < .5, [round(x, 1) for x in e])
    LY = rows("lyle_match.csv"); st_ = {r["name"]: r["status"] for r in T}; main = {r["name"] for r in T if r["cls"] in "ABN"}; mine = {r["name"] for r in LY}; F["ly_n"] = str(len(mine)); F["ly_steady"] = str(sum(r["lyle_verdict"] == "STEADY" for r in LY)); F["ly_up"] = str(sum(r["lyle_verdict"] == "BRIGHTENED" for r in LY)); F["ly_new"] = str(len(main - mine))
    check("the sources tested before by Lyle are all in the first group, one match each, none faded there or here", mine <= main and len(LY) == len(mine) and all(st_[n] == "there" for n in mine) and int(F["ly_steady"]) + int(F["ly_up"]) == len(LY))
    for k, n in (("l1", "C25-681210"), ("l2", "C25-52860")): r = next(r for r in T if r["name"] == n); p_, _, s_, h_ = rule(*num(r, *K), U); F[k + "_ratio"] = f"{float(r['f356']) / p_:.2f}"; F[k + "_sigma"] = f"{s_:.1f}"; check(f"{n} does not meet the rule", not h_ and s_ < 5)
    SB = [r for r in T if r["cls"] == "B"]; nb, kb = sum(float(r["recall"]) for r in SB), sum(r["status"] == "FADED" for r in SB); F.update(b_rate=f"{100 * kb / nb:.0f}", b_lo=f"{100 * quant(kb, nb - kb + 1, .025):.1f}", b_hi=f"{100 * quant(kb + 1, nb - kb, .975):.0f}")
    sp = [r for r in T if r["z_spec"]]; F["sp_n"] = str(len(sp)); F["sp_new"] = str(sum(r["cls"] in "ABN" and r["name"] not in mine for r in sp)); check("no source with a published spectrum is counted as faded", all(r["status"] == "there" for r in sp), len(sp))
    zero = [r for r in T if r["catalogue_radius_arcsec"] and float(r["catalogue_radius_arcsec"]) < .01]; F["zero_n"] = str(len(zero)); check("the faded source has zero size in the catalogue", o in zero)
    Z = rows("redshift.csv")[0]; F.update(z_best=f"{float(Z['z_best']):.1f}", z_l68=f"{float(Z['z_low68']):.1f}", z_u68=f"{float(Z['z_high68']):.1f}")
    F["all_n"] = str(len(T)); F["b_n"] = str(sum(r["cls"] == "B" for r in T))
    m = next(r for r in T if r["name"] == "C25-598297"); p2, _, s2, h2 = rule(*num(m, *K), U); F.update(nm_pred=f"{p2:.0f}", nm_f356=f"{float(m['f356']):.0f}", nm_e356=f"{float(m['e356']):.0f}", nm_sigma=f"{s2:.1f}"); check("the near miss does not meet the rule", not h2)
    C = rows("controls.csv"); R = sorted((float(r["f356"]) / float(r["pred"]), r["name"], r["fired"]) for r in C); F["ctl_n"] = str(len(C)); F["ctl_others"] = str(len(C) - 1); F["ctl_fired"] = str(sum(r["fired"] == "True" for r in C)); F["ctl_next"] = f"{min(q[0] for q in R if q[2] != 'True'):.2f}"
    check("no steady source but the flagged one has as low a ratio as the faded target", sum(q[0] <= float(F["ratio"]) for q in R if q[2] != "True") == 0)
    low = {r["name"] for r in T if float(r["f356"]) / rule(*num(r, *K), U)[0] < min(q[0] for q in R if q[2] != "True")}; check("tested sources lower than every steady source: the target, the near miss and the two low ones", low == {"C25-62770", "C25-598297", "C25-681210", "C25-52860"}, sorted(low))
    faint = [float(r["f356"]) / float(r["pred"]) for r in C if float(r["pred"]) < 60 and r["fired"] != "True"]; F["ctl_faint"] = str(len(faint)); F["ctl_faint_next"] = f"{min(faint):.2f}"
    E = rows("exposures.csv"); X = [r for r in E if r["name"] == "C25-62770"]; F["exp_n"] = str(len(X)); check("positive in every single exposure", len(X) == 8 and all(float(r["flux"]) > 0 for r in X))
    q = [float(r["flux"]) / float(r["err"]) for r in X]; clear = sum(v >= 2.5 for v in q); F["exp_clear"] = str(clear); F["exp_weak"] = f"{min(q):.1f}"; w = X[q.index(min(q))]
    check("seven exposures above 2.5 sigma; the eighth is the last one in F444W", clear == 7 and w["filter"] == "F444W" and w["date_utc"] == max(r["date_utc"] for r in X))
    for f in ("F277W", "F444W"):
        L = [tuple(num(r, "flux", "err")) for r in X if r["filter"] == f]; a, e = wmean(L); j = min(wmean(L[:i] + L[i + 1:])[0] / wmean(L[:i] + L[i + 1:])[1] for i in range(len(L))); F["s" + f[1:4]] = f"{a:.0f}"; F["se" + f[1:4]] = f"{e:.0f}"; F["ss" + f[1:4]] = f"{a / e:.1f}"; F["jk" + f[1:4]] = f"{j:.1f}"; F["sn" + f[1:4]] = str(len(L))
    pos = [tuple(num(r, "x", "y")) for r in X if r["filter"] == "F277W"]; sep = [math.dist(a, b) for i, a in enumerate(pos) for b in pos[i + 1:]]; F["dmin"] = f"{min(sep):.0f}"; F["dmax"] = f"{max(sep):.0f}"; check("no flagged pixel within 1.5 pixels of the source", all(r["bad"] == "0" for r in X)); F["filled"] = str(sum(int(r["filled"]) for r in X))
    L = [tuple(num(r, "flux", "err")) for r in E if r["name"] == "C25-598297" and r["filter"] == "F444W"]; F["nm_jk"] = f"{min(a / b for a, b in L):.1f}"
    B = {r["filter"] + r["date"][:4]: r for r in rows("bands.csv")}
    for k, r in B.items(): F[k] = f"{float(r['flux']):.0f}"; F["e" + k] = f"{float(r['err']):.0f}"
    F["w_sigma"] = f"{rule(*num(B['F277W2023'], 'flux', 'err'), *num(B['F444W2023'], 'flux', 'err'), *num(B['F356W2025'], 'flux', 'err'), U)[2]:.1f}"
    RB = json.load(open(D / "robust.json")); G = {}; [G.setdefault((r["half_width_arcsec"], k), {}).__setitem__(r["filter"], (r["flux"], r[k])) for r in RB["noise"] for k in ("lower_half", "mad", "clipped")]
    CI = {(r["filter"], r["radius_arcsec"]): r for r in RB["circles"]}; cs = {q: [rule(*(CI[f, q][x] for f in ("F277W", "F444W", "F356W") for x in ("flux", k)), U)[2] for k in ("lower_half", "mad", "clipped")] for q in (.1, .15, .2)}
    [G.setdefault((15.1, k), {}).__setitem__(r["filter"], (r["flux"], r[k])) for r in RB["circles"] if r["radius_arcsec"] == .15 for k in ("lower_half", "mad", "clipped")]
    F.update(c10lo=f"{min(cs[.1]):.1f}", c10hi=f"{max(cs[.1]):.1f}", c20lo=f"{min(cs[.2]):.1f}", c20hi=f"{max(cs[.2]):.1f}"); check("stronger than the limit in a circle of 0.10 arcsec, weaker in one of 0.20", min(cs[.1]) > 5 > max(cs[.2]), [(k, [round(x, 2) for x in v]) for k, v in cs.items()])
    sg = sorted(rule(*v["F277W"], *v["F444W"], *v["F356W"], U)[2] for v in G.values()) + [s, float(F["w_sigma"])]; F.update(r_lo=f"{min(sg):.1f}", r_hi=f"{max(sg):.1f}", r_n=str(len(G)), r_below=str(sum(v < 5 for v in sg[:-2])))
    check("the noise estimates straddle the limit of 5 sigma; the plan's own value is above it", min(sg) < 5 < s, [round(v, 2) for v in sg])
    F["s444only"] = f"{(float(o['f444']) - float(o['f356'])) / math.hypot(float(o['e444']), float(o['e356'])):.1f}"
    SP = {r["filter"]: r["distance_arcsec"] for r in RB["spike"]}; F.update(sp23=f"{SP['F277W']:.1f}", sp25=f"{SP['F356W']:.1f}", gal_sep=f"{RB['place'][0]['sep_arcsec']:.1f}")
    check("no light above 2 sigma in any filter at the place of the ground-based catalogue source", len(RB["place"]) == 7 and all(r["flux"] < 2 * float(B[r["filter"] + r["year"]]["err"]) for r in RB["place"]))
    # a steady galaxy with very strong lines: band edges in micron (as in the Skydex entry lensed-sn-pairs-rxcj2211-macsj0553-hendrik), lines at 0.5007 and 0.6563 micron
    ED = {"F277W": (2.42, 3.13), "F356W": (3.14, 3.98), "F444W": (3.88, 4.98)}; z1, z2 = ED["F356W"][1] / .6563 - 1, ED["F277W"][1] / .5007 - 1; z = (z1 + z2) / 2; F.update(z_lo=f"{z1:.2f}", z_hi=f"{z2:.2f}")
    width = lambda f, c, b: (f / c - 1) * 1e4 * (ED[b][1] - ED[b][0]) / (1 + z); c3 = float(o["f356"]) + 2 * float(o["e356"]); m2, e2 = wmean([tuple(num(o, "f356", "e356")), tuple(num(B["F200W2025"], "flux", "err"))]); ew = [width(float(o[k]), c, b) for c in (c3, m2 + 2 * e2) for k, b in (("f277", "F277W"), ("f444", "F444W"))]
    F.update(ew1=f"{round(min(ew[:2]), -2):,.0f}", ew2=f"{round(min(ew[2:]), -2):,.0f}"); check("a steady galaxy would need line widths above 2,000 angstrom in both bands", min(ew) > 2000, [round(v) for v in ew])
    a, b = B["F277W2023"], B["F200W2025"]; F["sig200"] = f"{(float(a['flux']) - float(b['flux'])) / math.hypot(float(a['err']), float(b['err'])):.1f}"; F["f200lim"] = f"{float(b['flux']) + 2 * float(b['err']):.0f}"; F["f200ab"] = f"{ab(float(b['flux']) + 2 * float(b['err'])):.1f}"
    F["high150"] = f"{100 * float(B['F150W2023']['blank_as_high']):.0f}"; F["low115"] = f"{100 * float(B['F115W2023']['blank_as_low']):.0f}"
    N = [float(r["f356"]) / float(r["steady"]) for r in rows("neighbours.csv")]; F["nb_n"] = str(len(N)); F["nb_med"] = f"{st.median(N):.2f}"
    J = rows("blind.csv"); g = lambda k: [r for r in J if r["kind"] == k]; F["bl_steady"] = str(len(g("steady"))); F["bl_blank"] = str(len(g("blank")))
    check("blind reader: target there, then gone", [(r["early"], r["late"]) for r in g("target")] == [("yes", "no")]); check("blind reader: no steady source called gone", all(r["late"] == "yes" for r in g("steady"))); check("blind reader: nothing seen at blank places", all((r["early"], r["late"]) == ("no", "no") for r in g("blank")))
    M = json.load(open(D / "motion.json")); rate = (M["offset_arcsec"] + M["steady_p95"]) / M["hours"]; F.update(mo_off=f"{M['offset_arcsec']:.3f}", mo_min=f"{60 * M['hours']:.0f}", mo_n=str(M["steady_n"]), mo_au=f"{math.floor(147.8 * abs(math.cos(math.radians(M['elongation_deg']))) / rate / 50) * 50}")
    F["host_sep"] = f"{min(float(q['sep_arcsec']) for q in rows('near_2025.csv') if float(q['sigma']) >= 5):.1f}"
    return F


if __name__ == "__main__":
    F = facts()
    if len(sys.argv) < 3:
        print(json.dumps(F, indent=0))
    else:
        t = (D / "template.md").read_text(encoding="utf8"); page = Path(sys.argv[2]).read_text(encoding="utf8").replace("\r\n", "\n"); miss = set(re.findall(r"\{\{(\w+)\}\}", t)) - set(F); check("every number of the template is computed here", not miss, miss or "")
        norm = lambda s: re.sub(r"(tree/)[0-9a-f]{40}", r"\1COMMIT", s).strip(); want = norm(re.sub(r"\{\{(\w+)\}\}", lambda m: F.get(m[1], "?"), t)); got = norm(page)
        for lab, i in (("front matter", 1), ("body", 2)):
            a, b = want.split("---\n", 2)[i].splitlines(), (got.split("---\n", 2) + ["", "", ""])[i].splitlines(); bad = [(x, y) for x, y in zip(a + [""] * (len(b) - len(a)), b + [""] * (len(a) - len(b))) if x != y]; check(f"{lab}: {len(a)} lines equal the template filled with the computed numbers", not bad, bad[:1] or "")
    print("ALL PASS" if all(OK) else "SOME FAIL", len(OK)); sys.exit(not all(OK))
