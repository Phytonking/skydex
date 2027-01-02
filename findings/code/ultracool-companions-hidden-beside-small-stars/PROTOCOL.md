# Close ultracool companions (written before the query, 2027-01-02)
Theory: DR3 often gave no parallax to a faint source within ~2 arcsec of a brighter star. DR4 does. Such sources have no BP/RP, so colour searches skip them. Some are L dwarfs beside late M dwarfs, like 2MASS J1715+1809 B.
Sample: DR4, parallax > 10, parallax/error > 10, 15+ visibility periods, no RP magnitude, M_G > 14.5, RUWE < 1.6.
Pair: a brighter DR4 source within 3 arcsec, parallax within 3 sigma (and 10 percent), motion difference below the bound limit (1.5 x escape speed for the summed masses, plus 3 sigma).
Type: M_G alone cannot split an ultracool dwarf from a cold white dwarf. Ultracool is claimed only with evidence: a resolved red colour (Legacy r-z, UKIDSS/VHS J, PS1), a spectrum, or a combined-light test.
Novelty: DR3 had no parallax for it, or no list names the companion (El-Badry 2021, WDS, MSC, UltracoolSheet, UCDC, Roske, Gagné, SIMBAD, Skydex, GitHub).
Controls: count the known ones that come back; shift positions by 30 arcsec to count chance pairs.

Changes and choices made after the query:
- The query kept sources with any BP/RP; only those without RP were used. The brighter star had to have parallax/error > 15 and lie within 5 arcsec.
- Evidence of type became the blended BP-RP of the brighter star (f.py), plus the DR4 pseudocolour below 1.45 as a second check.
- Firm = measured BP-RP more than 3 sigma redder than it would be with a white dwarf companion. Probable = 2.5 to 3 sigma.
- Left out by hand: three pairs known to SIMBAD or WDS (2MASS J1707-0558, SIPS J1930-1943, SIPS J2145-6158); 50839703979318272 (pseudocolour 1.52); 1274622533970720256 (RUWE 1.6, motion at the limit); 4789639815016624640 (earlier Gaia entry, already in a paper).
- 32 more new pairs failed the type test and are not listed as ultracool.

Correction, 2027-01-02: Gaia numbers can change between DR3 and DR4. All pairs were compared again with DR3 by position, and with Shariat et al. 2025. The middle star of J1629-4304 was already listed there.
