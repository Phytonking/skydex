"""Bulk epoch data for stars of ANY magnitude, from Gaia@AIP's Data Delivery Service. No account needed.

fetch(ids, product, cache): up to 1,000 ids per job, saved as {id}_{PRODUCT}.csv like gaia.epoch. Returns (found, missing).
Use cdn.py for G < 16 (seconds per star); use this for fainter stars, where ESA's per-source DataLink is slow.
CLI: python aip.py EPOCH_ASTROMETRY CACHE_DIR ID...
Checked Dec 2026: epoch astrometry identical to ESA's for a control star. Only that product's CSV layout is tested.
The sync TAP endpoint was returning 503, so this uses async jobs. Never open other users' jobs in the public job list.
"""
import csv, re, sys, time, urllib.parse, urllib.request
from collections import defaultdict
from pathlib import Path

TAP = "https://gaia.aip.de/tap/async"
DDS = "https://gaia.aip.de/uws/data-delivery"


def _call(url, data=None, timeout=900):
    body = urllib.parse.urlencode(data).encode() if data else None
    req = urllib.request.Request(url, body, {"User-Agent": "gaia-discovery-script"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.url, r.read().decode()


def _wait(url, limit=5400):
    t0 = time.time()
    while time.time() - t0 < limit:
        x = _call(url, timeout=60)[1]
        phase = re.search(r"<uws:phase>(\w+)", x).group(1)
        if phase == "COMPLETED":
            return x
        if phase in ("ERROR", "ABORTED"):
            raise RuntimeError(f"{phase}: {url}\n{x[-800:]}")
        time.sleep(10)
    raise TimeoutError(url)


def parse(text):
    """VOTable text -> {source_id: [row dicts]}. astropy rejects these files (booleans written as 'None')."""
    if "</VOTABLE>" not in text or "OVERFLOW" in text:
        raise RuntimeError("truncated or overflowed table")
    fields = re.findall(r"<FIELD[^>]*>", text)
    names = [re.search(r'name="([^"]+)"', f).group(1) for f in fields]
    arrays = {n for n, f in zip(names, fields) if "arraysize" in f and 'datatype="char"' not in f}
    out = defaultdict(list)
    for tr in re.finditer(r"<TR>(.*?)</TR>", text, re.S):
        row = {}
        for n, x in zip(names, re.findall(r"<TD>(.*?)</TD>|<TD ?/>", tr.group(1), re.S)):
            x = x.strip()
            if n in arrays:
                x = "(" + ", ".join("null" if q.lower() in ("nan", "none") else q for q in x.split()) + ")"
            elif x.lower() in ("nan", "none"):
                x = ""
            row[n] = x.lower() if x in ("True", "False") else x
        out[row["source_id"]].append(row)
    return out


def fetch(ids, product, cache):
    cache = Path(cache); cache.mkdir(parents=True, exist_ok=True)
    path = lambda i: cache / f"{i}_{product.upper()}.csv"
    todo = [str(i) for i in ids if not path(i).exists()]
    for k in range(0, len(todo), 500):
        part = todo[k:k + 500]
        q = "SELECT source_id FROM gaiadr4.gaia_source WHERE source_id IN (%s)" % ",".join(part)
        url, _ = _call(TAP, dict(LANG="ADQL", QUERY=q, PHASE="RUN"))
        _wait(url)
        job, _ = _call(DDS, dict(job_id=url.rstrip("/").split("/")[-1], table_name=product.lower()))
        _call(job + "/phase", dict(PHASE="RUN"))
        _wait(job)
        for i, R in parse(_call(job + "/results/votable")[1]).items():
            with open(path(i), "w", newline="") as h:
                w = csv.DictWriter(h, R[0].keys()); w.writeheader(); w.writerows(R)
        print(f"  AIP {min(k + 500, len(todo))}/{len(todo)}", file=sys.stderr, flush=True)
    found = [str(i) for i in ids if path(i).exists()]
    return found, [str(i) for i in ids if not path(i).exists()]


if __name__ == "__main__":
    f, m = fetch(sys.argv[3:], sys.argv[1], sys.argv[2])
    print("found", len(f), "missing", m)
