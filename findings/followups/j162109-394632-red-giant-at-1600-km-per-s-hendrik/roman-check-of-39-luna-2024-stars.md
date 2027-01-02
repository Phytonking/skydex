---
parent: j162109-394632-red-giant-at-1600-km-per-s-hendrik
id: roman-check-of-39-luna-2024-stars
title: "Roman pictures of 39 Luna 2024 stars: none confirmed above the escape speed, 16 not as fast as published"
kind: follow-up
author: "Prashanth BN (@praz88)"
date: "2027-01-02"
summary: "None of 39 published fast stars is confirmed in Roman pictures of autumn 2026. 16 are not as fast as published, and 23 can't be told. The other 30 of the 69 were not photographed."
reproduce:
  command: "python3 findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/roman-check-of-39-luna-2024-stars/recompute.py"
  files:
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/roman-check-of-39-luna-2024-stars/recompute.py
      label: "Works the speeds and counts out again from the measured shifts"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/roman-check-of-39-luna-2024-stars/roman-check-39-stars.csv
      label: "All 39 stars: shift, speed, error, limit, verdict and remark"
  data_inputs: "Roman programme 1054 level-2 pictures (public bucket of STScI), VIRAC2, Gaia DR4, Luna et al. 2024"
images:
  figure: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/assets/roman-check-of-39-luna-2024-stars/speeds.webp
  figure_caption: "Figure 1. Speeds from Roman for 21 of the 39 stars, with 2 errors, against the published speeds and the escape speed. The other 18 undecided stars are not drawn."
evidence:
  - label: Data checked
    value: "39 of the 69 stars of Luna et al. 2024 (arXiv 2401.05630); Roman programme 1054, autumn 2026, about 12.8 years after the VIRAC2 places of 2014.0"
  - label: Result
    value: "0 confirmed, 16 not as fast as published (by 2 errors), 23 can't tell"
  - label: Had all moved as published
    value: "about 26 would have been confirmed (planted stars), fewer if the listed brightnesses are off"
---

## Findings
- None of the 39 stars is confirmed, 16 are not as fast as published, and 23 can't be told. The other 30 of the 69 were not photographed. Had all 39 moved as published, about 26 would have been confirmed.
- "Not as fast" means below the escape speed by at least 2 errors, at the distance given in the paper. It does not mean that the star stands still. "Can't tell" does not refute a claim.
- This follows Joshua Wolk's census of 1 January 2027 on this page (giant-census-gaia-dr4-and-virac2), which refitted all 69 stars from VIRAC2. For 8 of the 16 his adjusted speed is below our escape limit too (B01, B03, B04, B06, B08, B12, B59, B61). For the other 8 it is above (B20 only just), and Roman puts them below (B17, B19, B20, B21, B31, B34, B50, B57).
- Three stars stayed above 1,000 km/s in his adjusted fit. Roman gives 386 ± 101 km/s for B31. B32 can't be told. G02 was not photographed.
- Five stay open. B14, B35, B39 and B56 stand within 0.06 arcsec of the published place (our rules also allow a second light for B14, see Limits). By chance about 0.03 of the 39 stars would have an unrelated light of about the right brightness that near. Corrected on 2 January 2027: this page first went on "so the published motions of most of these four are probably about right". After a second look (next point) that holds for B39 and B56 only, and is doubtful for B14 and B35. The 0.06 was chosen after looking, and VIRAC2 entries that mixed two lights are not counted in that chance. B09 stands 0.04 arcsec from the refitted place and 0.08 from the published one.
- Added on 2 January 2027: a second look at the five, in the VISTA pictures of 2010 to 2019, decided none of them, and the 39 verdicts do not change. It gives B35 555 ± 74 km/s against 800 published, which is 3.3 of our errors lower, or about 2.4 with the error stated in VIRAC2 counted too; for B14, which stands in a crowd, the fit is not usable and we give no speed. The published motions come from the same VISTA pictures, so the agreement for B39 and B56 is no independent confirmation. The first check of this second look failed one of its ten marks; that mark was replaced after we had seen it, and the repeat on 27 other known fast stars passed every mark, the old one too.
- Whether those five beat the escape speed is not settled: Roman puts them above it by about 1 error or less. It depends on the paper's distance as well as on Roman's error. They drop below the limit if nearer than about 8.8 kpc (B09), 9.5 (B14), 9.8 (B35), 11.3 (B39) and 10.5 (B56), where the paper has 10.2, 10.8, 10.9, 11.8 and 11.4.
- B27 is not one of them. A light there would have 801 ± 98 km/s, but it stands 0.36 arcsec from the nearest predicted place and would be moving towards the Galactic centre. It is probably another star or a blend.

## How it was done
- Each star was looked for in up to 4 pictures per filter, its place tied to VIRAC2 stars in the same small field. The shift since 2014.0 gives the speed, with the Sun's share added as in the paper. The limit is the escape speed in MWPotential2014, 586 to 687 km/s; the paper's own model adds a bar and the central black hole to it. Our locked program held the limit at 687 km/s for the two stars within 0.17 kpc of the centre, where MWPotential2014 gives about 691 (B41) and 703 (B54). Both stay "can't tell" with either value.
- The rules and programs were locked before any of the 39 was looked at, and the 39 were opened once.
- The first full test failed one of its 10 marks by one star: 27 of 34 known fast stars came back at their motion, and 28 were needed. For 6 of the 7 missed stars the cause was the starting place; the seventh was mixed up with a neighbour in VIRAC2, which the repair does not cure.
- One repair was made and read by a second reader: a larger error for the starting place, and planted stars that start from a real VIRAC2 error. With it, the mark for planted moving stars was counted only on the 24 claims at least 3 expected errors above the limit (see Limits): 82 in 100 on open ground were called fast, and 80 were needed. Over all 39 it is 71 in 100 (66 with stars planted beside a neighbour, which gives the 26 above), which fails the mark as first locked. Known stars and the colour check were now measured from Gaia's place, and one mark was added. In the first run the colour check had asked to drop all four filters it looked at.
- The one rerun, on 39 known fast stars not used before, passed all 11 marks as repaired, with 38 of 39 back at their motion from Gaia's place. The Luna stars have no Gaia place. From VIRAC2's place (at an assumed 10 kpc) the true speed lies within 2 errors for 36 of the 39 known stars; 15 are called fast, 23 can't be told (11 of them only because they don't move away from the centre), and 1 is wrongly called slow.
- In the rerun, planted stars and pairs standing still were called fast 0 times in 304, and ordinary neighbours 0 times in 485. In the first full test 1 of 78 planted pairs made to look like a moved star was called fast.

## The 2014 places of VIRAC2 for fast stars in these fields
- For 40 known fast stars in these crowded fields, Gaia DR4 carried back to 2014.0 and VIRAC2 differ by 17 mas in the middle, and by 57, 90, 126 and 202 mas for four of them. VIRAC2 states errors of 1 to 2 mas for such stars.
- We therefore used an error of 20 mas in each direction for the starting place. It is a choice, not a measured offset: 74 of the 80 differences in one direction lie within twice that. This was measured for these 40 stars only, not for VIRAC2 as a whole.

## Limits
- One of the 16 could be a mix-up. In the tests 2 of 73 known fast stars came out slow because VIRAC2's place for them was off.
- The least sure of the 16 are B20, B31, B50 and B57, at 2.3 to 2.5 errors under the limit. B20 and B57 rest on 2 pictures each, and B20 stands in the glow of an overexposed star, which may shift its measured place. If these four are about 0.4 to 0.5 kpc farther than the paper says, they are no longer 2 errors under it. For the next ones, B06 and B21, that takes about 1.3 kpc (B17 about 1.6).
- For 15 stars the published speed is less than 3 expected errors above the limit. "Expected" is the error we assumed before the opening: 20 mas for the starting place and 8 mas for Roman's over 12.77 years, which is about 80 km/s at 10 kpc. These 15 were named before the opening and are marked in the table ("claim_under_3_expected_errors" in the table file). A true one would be confirmed only about half the time: 32 of 60 planted stars that moved as published were, and 0 of 4 at B56 (3 of 4 there in the first full test, before the larger error was used).
- The errors really measured, those in the table, are larger than that for all 34 stars with a measured speed, and for 12 of them by more than half. With them, ten more published speeds are less than 3 errors above the limit: B09, B14, B15, B20, B33, B43, B49, B50, B62 and B63. There too a true one could be missed: in the rerun 29 of 40 planted stars that moved as published were confirmed at these ten. Five stars have no measured speed (B02, B11, B16, B32 and B55).
- Four remarks from the sharper GALACTICNUCLEUS list of 2015 were made after the opening and are not part of the verdicts: B31, B32, B41 and B54. Those for B32, B41 and B54 speak against the claims, which stay "can't tell" here. The one for B31 shows that its two fainter neighbours were already there.
- Gaia DR4 has four stars within 1.05 arcsec of the 39 listed places (two at B14, one each at B04 and B55), all 0.6 to 0.85 arcsec away. None is clearly the listed star. At B14 Gaia shows a star about 0.1 arcsec from the second light already in 2017.5, so that light is probably not the listed star. This was seen after the opening and changes no verdict.
- Distances are the paper's, and the speed errors here leave out the error of those distances (about 0.45 kpc is typical for its whole list). With it added, all 16 still lie at least 2.2 errors under the limit. Motion along the line of sight, and pairs closer than about 0.1 arcsec, can't be seen.

## The 39 stars
Speeds in km/s across the sky, with one error. "Refit" is the speed from Joshua Wolk's adjusted fit. Where two lights could be the star, the speed is that of the one nearer to the old place.

For the 16, the remarks name every other light that our program fitted within 1.1 arcsec of the star with at least a fifth of its listed brightness, and every star whose centre is overexposed in Figure 2 (at B20 just above the square). "Times as bright" is measured against the listed brightness of our star. Distances are from the star as Roman shows it, and for overexposed stars from its 2014 place to the place in Gaia DR4. At B12 and B34 an overexposed star stands at the edge of the square, about 1.6 arcsec away or more.

Each of these lights was looked up in VIRAC2 again. "Not in VIRAC2" means that no other star of that list stands within 0.7 arcsec. At B20 the program also fitted a light 1.2 arcsec away that is only the glow of the overexposed star, and we left it out. For the 23 the remark gives the reason for the verdict and does not name every neighbour.

Five matches were missed. Our program looked for each VIRAC2 star where its listed motion puts it today, and where that motion is wrong it took the star for an unlisted light (B43, B49, B50, B54 and B57). The table keeps the verdicts of the locked program. Worked out again with the five matches, B50 and B57 stay below the limit, by more errors than before. B43 (456 ± 87 km/s) and B49 (681 ± 97 km/s) still can't be told. B54 would count as not as fast: 492 ± 88 km/s, 2.2 errors under its limit. This was seen after the opening and not tested with planted stars, so B54 stays "can't tell".

| Star | Published | Refit | Escape limit | Roman | Verdict | Claim less than 3 expected errors above the limit | Remark |
|---|---|---|---|---|---|---|---|
| B01 | 1073 | 558 | 588 | 200 ± 111 | not as fast as published |  | a light 0.55 times as bright at 0.83 arcsec, not in VIRAC2; a light 0.57 times as bright at 1.06 arcsec, not in VIRAC2; an overexposed star 1.4 arcsec away |
| B02 | 983 | 790 | 628 | none of the right brightness | can't tell |  | the brightest light near the old place is only 0.58 as bright |
| B03 | 1011 | 428 | 687 | 156 ± 69 | not as fast as published |  | an overexposed star 1.4 arcsec away |
| B04 | 839 | 388 | 661 | 256 ± 73 | not as fast as published | yes | a VIRAC2 star 4.3 times as bright at 0.83 arcsec |
| B06 | 831 | 598 | 628 | 363 ± 82 | not as fast as published | yes | a VIRAC2 star 1.5 times as bright at 0.87 arcsec |
| B08 | 1129 | 211 | 628 | 266 ± 99 | not as fast as published |  | a light 0.26 times as bright at 0.78 arcsec, not in VIRAC2; a VIRAC2 star 1.5 times as bright at 0.96 arcsec; a VIRAC2 star 7.2 times as bright at 0.96 arcsec; a VIRAC2 star 0.28 times as bright at 1.06 arcsec |
| B09 | 1045 | 901 | 626 | 772 ± 152 | can't tell |  | 0.08 arcsec from the published place and 0.04 from the refitted one; dim, with other lights near |
| B11 | 1021 | 532 | 614 | none of the right brightness | can't tell |  | the two lights near the old place are other VIRAC2 stars |
| B12 | 863 | 440 | 616 | 288 ± 89 | not as fast as published | yes | a VIRAC2 star 1.2 times as bright at 0.55 arcsec |
| B14 | 948 | 540 | 609 | 722 ± 151 | can't tell |  | one light fits the published place; another could be the star by our rules, but Gaia shows a star near it already in 2017 (seen after the opening; 3 pictures) |
| B15 | 1418 | 475 | 615 | 290 ± 367 | can't tell |  | hardly moved, a bright neighbour spoils the speed |
| B16 | 824 | 551 | 586 | none of the right brightness | can't tell | yes | no light of the right brightness; the one nearest the old place is only 0.39 times as bright |
| B17 | 900 | 719 | 591 | 281 ± 96 | not as fast as published |  | a VIRAC2 star 1.1 times as bright at 1.05 arcsec |
| B19 | 961 | 870 | 651 | 346 ± 80 | not as fast as published |  | a VIRAC2 star 4.0 times as bright at 0.81 arcsec; a light 0.24 times as bright at 0.91 arcsec, not in VIRAC2; no clear star in Figure 2 and found in 5 of 9 pictures |
| B20 | 907 | 613 | 609 | 335 ± 116 | not as fast as published |  | among the least sure of the 16; an overexposed star 1.8 arcsec away; its glow reaches the star |
| B21 | 775 | 689 | 594 | 305 ± 92 | not as fast as published | yes |  |
| B23 | 794 | 793 | 608 | 510 ± 118 | can't tell | yes | moved about 2/3 of the way; speed near the limit |
| B24 | 788 | 644 | 594 | 461 ± 109 | can't tell | yes | moved about 2/3 of the way; a second light could be it by our rules, but stands 0.11 arcsec from another VIRAC2 star |
| B27 | 1112 | 758 | 627 | 801 ± 98 | can't tell |  | a light 0.36 arcsec from the nearest predicted place and moving towards the centre; probably another star or a blend |
| B31 | 1240 | 1012 | 621 | 386 ± 101 | not as fast as published |  | among the least sure of the 16; a VIRAC2 star 5.5 times as bright at 0.60 arcsec; a light 0.35 times as bright at 0.72 arcsec, not in VIRAC2; a light 0.23 times as bright at 0.78 arcsec, not in VIRAC2; seen after the opening: the 2015 list shows the two fainter lights already there |
| B32 | 1576 | 1523 | 596 | none of the right brightness | can't tell |  | only two other listed stars there, one on either side; seen after the opening: the sharper 2015 list shows the same two and nothing at the listed place |
| B33 | 900 | 779 | 595 | 418 ± 329 | can't tell |  | 2 pictures, bright neighbour |
| B34 | 851 | 771 | 591 | 86 ± 97 | not as fast as published | yes |  |
| B35 | 800 | 760 | 605 | 727 ± 122 | can't tell | yes | stands within 0.06 arcsec of the published place; speed too near the limit, other lights near |
| B38 | 770 | 752 | 596 | 489 ± 309 | can't tell | yes | near the published place, bright neighbour spoils the speed |
| B39 | 733 | 725 | 586 | 628 ± 97 | can't tell | yes | stands within 0.03 arcsec of the published place; speed too near the limit |
| B40 | 792 | 555 | 603 | 241 ± 184 | can't tell | yes | moved about half of the way; a second star could be it |
| B41 | 1875 | 51 | 687 | 495 ± 91 | can't tell |  | one star near the old place, one at the published place, where VIRAC2 has a star 3.8 times as bright within 0.1 arcsec; seen after the opening: the 2015 list already shows a star at the published place |
| B43 | 926 | 603 | 614 | 456 ± 351 | can't tell |  | 2 pictures, bright neighbour (a VIRAC2 star) |
| B49 | 1414 | 933 | 593 | 681 ± 336 | can't tell |  | two lights could be it by our rules; seen after the opening: one of them is another VIRAC2 star |
| B50 | 894 | 843 | 615 | 246 ± 159 | not as fast as published |  | among the least sure of the 16; two lights, 0.47 and 0.37 times as bright, at 0.71 and 0.95 arcsec; VIRAC2 lists them as one star |
| B54 | 1521 | 180 | 687 | 492 ± 251 | can't tell |  | hardly moved; a light near a predicted place blocks the verdict; seen after the opening: that light is another VIRAC2 star, and there is about 0.09 arcsec between the 2015 list and Roman, against about 0.5 published |
| B55 | 1235 | 722 | 611 | none of the right brightness | can't tell |  | only faint lights near the old place; a VIRAC2 star 15.6 times as bright 0.89 arcsec from it |
| B56 | 767 | 766 | 594 | 687 ± 93 | can't tell | yes | stands within 0.03 arcsec of the published place; speed too near the limit; in the rerun none of the 4 planted stars that moved as published was recognised here |
| B57 | 836 | 684 | 613 | 382 ± 92 | not as fast as published | yes | among the least sure of the 16; a VIRAC2 star 0.26 times as bright at 0.77 arcsec |
| B59 | 770 | 576 | 596 | 185 ± 95 | not as fast as published | yes |  |
| B61 | 1073 | 593 | 651 | 268 ± 102 | not as fast as published |  | an overexposed star 1.3 arcsec away |
| B62 | 1036 | 152 | 601 | 173 ± 356 | can't tell |  | 2 pictures, bright neighbour; hardly moved |
| B63 | 938 | 913 | 617 | 1729 ± 226 | can't tell |  | split into several lights |

![Figure 2. All 39 stars in Roman's pictures, 3.2 arcsec across each, north up and east to the left. Blue cross: place in 2014. Green ring: published place now. Orange squares: lights of about the right brightness. Two squares: either could be the star. None: no such light. Small black patches (B06, B21, B54): detector pixels that Roman's own processing marks as not to be used.](findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/assets/roman-check-of-39-luna-2024-stars/all-39-stars.webp)

## Earlier work
Searched on 2 January 2027, 07:09 to 07:12 UTC: SkyDex, arXiv, Zenodo, GitHub, Hugging Face and the web, with the words "hypervelocity Roman", "hypervelocity bulge", "hypervelocity VIRAC2" and "Roman 1054", and SkyDex again at 08:23 UTC with "Roman proper motions Galactic Center". We found no earlier Roman check of these stars. Others have published from the same Roman pictures. One of them measures star motions: "The first Roman astrometric catalog" by pmcao (SkyDex, roman-first-astrometric-catalog, 18 December 2026) has 16.2 million motions near the Galactic centre, from Roman pictures 8 to 33 days apart. Its typical errors are 237 mas/yr in right ascension and 97 in declination, and our 39 stars would move 13 to 52 mas/yr as published, so it can't test them. Its own search for stars with large motions found none it trusts. The Roman GBTDS Commissioning Catalog (arXiv 2612.19240) gives places and brightness but no motions, and we did not match the 39 to it. The lists we could match (microlensing candidates, eclipsing pairs, red stars, nebulae, changing stars) hold none of the 39 within 1.5 arcsec. Wojtkowska and Poleski (arXiv 2403.03311) tested the 2019 list of the same group with OGLE (30 of its 34 stars) and confirmed none of them as hypervelocity.

Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it.
