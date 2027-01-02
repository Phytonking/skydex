# Infrared-faint white dwarfs among cold white dwarfs that DR3 already knew (written before the magnitude lookup, 2027-01-01)
Sample: cwd/wd.json (DR4, within 133 pc, M_G>15, good fit, pm>40) with a DR3 parallax.
Preselect with Gaia G-RP using the known stars of Bergeron et al. 2022 as calibration; report how many known ones the cut recovers.
Candidate = r-i < 0 by more than its error in Pan-STARRS or NSC, and the same sign in a second source (SDSS, DES/NSC, i-z or Gaia G-RP).
r-i between 0 and 0.2 is only listed if i-z < -0.1 with error < 0.07 (Bergeron's milder group).
New = absent from Bergeron 2022, Caron 2023, Kilic 2020, SIMBAD as IR-faint / with a spectrum, MWDD if readable, Skydex, GitHub.

Change made after seeing the first list (68 not in Bergeron): r-i < 0 alone also lets in warm ultramassive stars (e.g. J2211+1136, DAH). New rule, set with the known stars:
ordinary line r-i = -0.11 + 0.60 (g-r) (DA/DC colours from 4,500 to 10,000 K, by eye from model colours; tested below on ordinary stars); deficit D = (r-i) - line.
Keep D < -0.20 at >4 sigma in the best survey, no survey with D > -0.10, and i-z not above +0.10 by more than 2 sigma.

Removed by hand after the strict test (41 passed): J1830-3620 (g-r of 1.5, so not a white dwarf colour), J0130-2711 (r-i of +0.3), J0539-5403 (already on Skydex, by Romain Simon), J1337-0548 (UKIDSS J = 19.19 does not fade). Left: 37.
Companion search (k.py) and the spectra (g.py, h.py) came after the list was fixed and did not change it.
