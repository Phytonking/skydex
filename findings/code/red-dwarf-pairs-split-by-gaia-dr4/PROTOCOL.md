# Red dwarf pairs in the gap (written before matching, 2027-01-02)
Idea: El-Badry 2021 need a good DR3 parallax for both stars. Close red dwarf pairs often lacked one. DR4 gives it.
Sample: the DR4 stars already downloaded: parallax > 9.3, parallax/error > 15, G < 20 (c.json), and parallax > 10, parallax/error > 10, G > 17.5 (a.json).
Pair: 0.15 to 10 arcsec; parallaxes agree within 3 sigma; relative speed below escape speed for 1.5 Msun plus 3 sigma error; motion > 20 mas/yr (50 in the crowded plane).
New = DR3 (matched by position) has no parallax, or parallax/error < 5, for at least one star; not in El-Badry 2021 or Shariat 2025 by number and by position; not in WDS within 15 arcsec; no SIMBAD double; not on Skydex as a pair; not in Hartman & Lepine 2020.
Pairs in Gaia's own resolved-pair table are kept and marked. Pairs in optical_pair are doubtful.
Type: both stars on the main sequence below absolute G 8 (white dwarfs left out).
Control: shifts of 30 and 60 arcsec, six ways, same cuts.

Changes and choices made after matching (2027-01-02)
- 13,343 pairs passed; 7,159 were not in El-Badry 2021 by number; 4,929 of those are in ESA's nss_resolved_pair and were taken out (planned: keep and mark).
- Kept only 0.15 to 1.5 arcsec. Wider pairs are mostly chance or already listed, and the light test fails there.
- Added the light test: BP and RP take in both stars, G only one. Extra light seen / expected must be 0.6 to 1.5 and more than 2%.
- Added: Gaia's flag unreliable_astrometry must not be set for either star. This removed 297 pairs that pass the light test.
- Pairs nearer than 25 pc left out: several are false solutions, and imaging surveys there are many.
- WDS was matched from the full file within 10 arcsec. Also matched: Robo-AO (Lamman 2020), Winters 2019, POKEMON I, II, IV, SOAR (Vrijmoet 2022), Mason 2018, VLT/NaCo (arXiv 2302.03746).
- Hartman & Lepine 2020 was not checked: it is a list of wide pairs.
- Pairs in Gaia's table nss_multiplicity are kept and marked. It links numbers only.
