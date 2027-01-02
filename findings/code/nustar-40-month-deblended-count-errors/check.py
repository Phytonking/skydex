"""Recomputes the numbers of the entry. Python standard library only, offline.
heasarc_rows.csv: HEASARC TAP answer for table nustarssc (all 498 rows), 2027-01-02.
authors_file_rows.csv: the three columns e_Sdbcts, e_Hdbcts, e_Fdbcts of VizieR J/ApJ/836/99 table5.dat."""
import csv, math, os, statistics
here = os.path.dirname(os.path.abspath(__file__))
def read(n):
    with open(os.path.join(here, n), newline="") as f: return list(csv.DictReader(f))
H = read("heasarc_rows.csv"); A = {r["name"]: r for r in read("authors_file_rows.csv")}
def near(a, b, t=0.01): return abs(a - b) < t
def formula(n): return 1 + math.sqrt(n + 0.75)   # the paper's 84% upper error on n counts
assert len(H) == len(A) == 498
total_bck = total_other = 0
print("band | =background | detected: =total-net | formula: error, net error, deblended net error | db=total | median ratio")
for b in ("sb", "hb", "fb"):
    v = lambda r, k: float(r[k.format(b)])
    bck = [r for r in H if near(v(r, "db_{}_counts_error"), v(r, "{}_bck_counts"))]
    other = [r for r in H if r not in bck]
    det = [r for r in H if v(r, "db_{}_net_counts_error") >= 0]
    tmn = sum(near(v(r, "db_{}_counts_error"), v(r, "db_{}_counts") - v(r, "db_{}_net_counts")) for r in det)
    plain = sum(near(v(r, "{}_counts_error"), formula(v(r, "{}_counts")), 0.0015) for r in H)
    nd = [r for r in H if v(r, "{}_net_counts_error") >= 0]
    pnet = sum(near(v(r, "{}_net_counts_error"), formula(v(r, "{}_counts")), 0.0015) for r in nd)
    dnet = sum(near(v(r, "db_{}_net_counts_error"), formula(v(r, "db_{}_counts")), 0.0015) for r in det)
    same = sum(v(r, "db_{}_counts") == v(r, "{}_counts") for r in H)
    ratio = statistics.median(v(r, "db_{}_counts_error") / v(r, "{}_counts_error") for r in H)
    print(b, "|", len(bck), "|", tmn, "of", len(det), "|", f"{plain}/498, {pnet}/{len(nd)}, {dnet}/{len(det)}", "|", same, "|", round(ratio, 2))
    for r in other:
        print("   not the background value:", r["name"], v(r, "db_{}_counts_error"), "background", v(r, "{}_bck_counts"),
              "ratio", round(v(r, "db_{}_counts_error") / v(r, "{}_bck_counts"), 3))
    assert len(bck) == 496 and tmn == len(det) and plain == same == 498 and pnet == len(nd)
    assert all(near(float(A[r["name"]][f"db_{b}_counts_error"]), v(r, "db_{}_counts_error"), 0.0015) for r in H)
    total_bck += len(bck); total_other += len(other)
    # control 1: a column that does hold the error must not match the background
    c1 = sum(near(v(r, "{}_counts_error"), v(r, "{}_bck_counts")) for r in H)
    # control 2: the background of the neighbouring row must rarely match
    c2 = sum(near(v(H[i], "db_{}_counts_error"), v(H[i - 1], "{}_bck_counts")) for i in range(len(H)))
    print("   controls: plain error = background in", c1, "rows; neighbour row's background in", c2, "rows")
    assert c1 == 0 and c2 < 10
print("values equal to the background column:", total_bck, "; others:", total_other)
assert (total_bck, total_other) == (1488, 6)
print("OK")
