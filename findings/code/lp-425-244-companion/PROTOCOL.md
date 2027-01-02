Question: which stars within 50 pc wobble strongly in Gaia DR4 but have no orbit or acceleration in any ESA table, and can we find their orbit?
Rules set before looking: parallax > 20 mas, G < 17.5, ruwe > 2, not in nss_two_body_orbit, nss_multiple_orbits, nss_acceleration_astro (nor their supplements), not in nss_resolved_pair.
Orbit counted if: at least 25 visits; F against the curved path > 30; period < 1.5 x time span; next best period much worse.
Then: scan-gap test when a neighbour lies within 2", brightness against colour (twin test), novelty.

Changes made after looking:
- The Gaia-only period was first 6.5 years. Adding the UCAC5 motion moves it to 16 to 45 years, longer than the rule allowed. The rule was meant for orbits from Gaia alone.
- Stars with fits in exopo.st or orbits in OpenOrbit v2.4 were removed after we learned of these lists. Of 79 stars, 13 were left, and 12 of those fail for other reasons: a stretched or poor image (possible close double), a known double, or a fit that is not believable.

Names in the scripts: `b` is orbit_search_functions.py, `f` is mass_function.py, `v` is fit_joint.py, `oo` is openorbit_lookup.py.
