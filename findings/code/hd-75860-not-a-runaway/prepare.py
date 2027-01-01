"""HD 75860: compare its old and new Gaia motion with its neighbours and with 26 years of positions.
Inputs: field.csv (Gaia DR4 stars within 1 degree, written by the query in query.txt). Writes chart.csv and prints every number."""
import csv, math
HERE = __file__.rsplit("/", 1)[0] + "/"
DR3 = (-6.680, 0.043, 4.792, 0.048)                 # gaiadr3.gaia_source
ORB = (-5.5054, 0.0130, 4.3226, 0.0181)             # gaiadr4.nss_two_body_orbit, motion of the centre of mass
COMP = (-5.6372, 4.3991)                            # gaiadr4.gaia_source, star B, 1.9 arcsec away
RA17, DE17 = 132.72179650504805, -43.75148548814045 # centre of mass, 2017.5
RA91, DE91 = 132.72185230684062, -43.75151737286535 # Hipparcos (new reduction), 1991.25
PLX = 0.4247                                        # mas, orbit parallax 0.3657 + 0.0590 zero-point
c = math.cos(math.radians(DE17))
HG = ((RA17 - RA91) * c * 3.6e6 / 26.25, (DE17 - DE91) * 3.6e6 / 26.25)
print("Hipparcos-to-Gaia motion %.2f %.2f mas/yr" % HG)
rows = []
for r in csv.DictReader(open(HERE + "field.csv")):
    if r["source_id"] == "5523827331394385536": continue
    sep = math.hypot((float(r["ra"]) - RA17) * c, float(r["dec"]) - DE17)
    b = float(r["tentative_parallax_bias"] or -0.05)
    if sep < 0.2 and abs(float(r["parallax"]) - b - PLX) < 0.05: rows.append((float(r["pmra"]), float(r["pmdec"]), sep))
near = lambda x, y: sum(math.hypot(a - x, b - y) < 0.3 for a, b, _ in rows)
print("neighbours within 0.2 deg at the same distance:", len(rows))
print("sharing the new motion:", near(ORB[0], ORB[2]), " sharing the DR3 motion:", near(DR3[0], DR3[2]))
med = lambda v: sorted(v)[len(v) // 2]
s = [r for r in rows if math.hypot(r[0] - ORB[0], r[1] - ORB[2]) < 0.6]
mx, my = med([r[0] for r in s]), med([r[1] for r in s]); k = 4.74 / PLX
print("group motion (%.2f, %.2f), n=%d" % (mx, my, len(s)))
for n, p in (("DR3", (DR3[0], DR3[2])), ("DR4 centre of mass", (ORB[0], ORB[2])), ("Hipparcos-Gaia", HG)):
    print(n, "speed across the sky relative to the group: %.1f km/s" % (k * math.hypot(p[0] - mx, p[1] - my)))
print("star B relative to the centre of mass: %.1f km/s" % (k * math.hypot(COMP[0] - ORB[0], COMP[1] - ORB[2])))
a, P, e, i = 2.0319 / PLX, 1888.57 / 365.25, 0.7508, 115.15
print("orbit: a1 = %.2f AU, line-of-sight half-swing K = %.0f km/s" % (a, 29.785 * a / P * math.sin(math.radians(i)) / math.sqrt(1 - e * e)))
with open(HERE + "chart.csv", "w") as f:
    f.write("pmra,neighbours,dr3,dr4,hipparcos\n")
    for x, y, _ in rows:
        if -8 < x < -3 and 2.5 < y < 6.5: f.write("%.3f,%.3f,,,\n" % (x, y))
    f.write("%.3f,,%.3f,,\n%.3f,,,%.3f,\n%.3f,,,,%.3f\n" % (DR3[0], DR3[2], ORB[0], ORB[2], HG[0], HG[1]))
