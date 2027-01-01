# Ultracool companions, second pass (rules written before looking, 2027-01-01)
Set A: Gaia DR4 stars with parallax 3.3 to 6.7 mas, parallax/error > 20, pm > 40 mas/yr; companions out to 10,000 au.
Set B: the stars of the first pass (parallax > 6.7) with pm > 60; companions beyond the first search, 5,000 to 20,000 au or 60 to 300 arcsec.
Colour cuts exactly as the final ones of the first pass (an2.py `ok`), fixed now. J < 21.5 AB.
Controls: the same stars shifted by 0.2 deg in RA*cos(dec) and 0.2 deg in Dec. Same cuts, same motion test.
Mover: fixed-background rejected at > 4 sigma, co-moving < 3 sigma, and fixed > 2x co-moving.
Then: Euclid spectrum type and its brightness must agree with the star's distance (within 1 mag). Publish only what passes all, with the shifted-star count.
Novelty: each catalogue queried alone (Kiwy 2022, WDS, Rothermich, dal Ponte, Carnero Rosell, Kervella), SIMBAD, UltracoolSheet, recent arXiv tables, Skydex.
