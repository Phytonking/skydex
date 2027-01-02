# White dwarf pairs in the gap (written before the query, 2027-01-02)
Idea: El-Badry et al. 2021 need parallax/error > 5 in (E)DR3 for both stars. Skydex lists of DR4 white dwarf pairs stop at 0.65 arcsec and mostly avoid the plane (|b| < 15). Pairs wider than 0.65 arcsec, or close to the plane, whose fainter star had no usable DR3 parallax should still be unlisted. Some may explain published white dwarfs with masses that are too low (Kilic 2026, Swan 2026: light of two stars taken as one).
Sample: DR4, parallax > 5, parallax/error > 8, visibility periods >= 15, and either M_G > 6 + 5 (BP-RP) or no BP-RP with M_G > 10.
Pair: 0.15 to 5 arcsec; parallaxes agree within 3 sigma (4 if apart < 1 arcsec is NOT allowed); relative speed below escape speed for 1.4 Msun plus 3 sigma error.
At least one star has a white dwarf colour. The other has one too, or has no colour and then needs a DR4 pseudocolour >= 1.45 with separation >= 0.75 arcsec. Others: "type open", not counted.
Control: shift one list by 30 and 60 arcsec in dec, count pairs.
Novelty: El-Badry ids, Heintz 2022, GF21, WDS, SIMBAD, all Skydex files by both ids, Skydex DR4 pair lists by position, arXiv 2612.05719 (resolved pair table), 2612.07721.
Low-mass test: published mass of pair members in Kilic and Swan against the same catalogue's single stars. Report whichever way it comes out.

Changes after the query (2027-01-02)
- The first count used a faulty sum and called no pair "both"; fixed.
- The control gave 123 chance pairs, mostly toward the galactic centre (|b| < 12, RA 235 to 300) and with small motion. Added cuts: motion > 20 mas/yr; the crowded region only with motion > 50.
- Groups: firm = both pseudocolours at least 1.45 and 0.75 arcsec or more apart; probable = lowest pseudocolour 1.38 to 1.45, or closer than 0.75 arcsec; doubtful = in ESA's table of chance pairs (optical_pair), or a star with RUWE above 2.
- The cut at 1.38 was set after the query. Single red dwarfs of the same brightness stay below 1.30; 98% of single white dwarfs are above 1.34.
- Left out by hand: pairs under 30 pc near the galactic centre (false parallaxes).
- Gaia numbers can change between DR3 and DR4. El-Badry 2021 and Shariat 2025 were therefore checked by position too; this removed 13 more pairs.
- A hidden third star was tested for J0012-0533 (RUWE 6.5) from the single visits. No physical orbit fits; the scatter is most likely light of the neighbour.
