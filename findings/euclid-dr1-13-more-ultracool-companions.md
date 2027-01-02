---
id: euclid-dr1-13-more-ultracool-companions
name: "Thirteen more ultracool companions of nearby stars in Euclid DR1, one of them a T dwarf"
batch_count: 13
short_description: "Thirteen faint red objects travel with stars 95 to 297 parsecs away, and Euclid spectra show their water vapour"
claim: "Thirteen ultracool dwarfs in Euclid DR1 share the motion of Gaia DR4 stars at 95 to 297 pc, at projected separations of 780 to 5,970 au. Euclid's public spectra give types from about M8 to T2, and the brightness of each fits its type at the distance of its star to within 1 mag. The best is a dwarf of about type T2 at 95 pc, 5,970 au from a red dwarf. Motions of random stars would match by chance for about half an object in the whole list. None has its own parallax or radial velocity."
claim_type: new discovery
status: candidate
kind: ultracool-dwarf-companion-candidates
uat:
- L dwarfs
- T dwarfs
- Wide binary stars
- Substellar companion stars
- Proper motions
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/euclid-dr1-13-more-ultracool-companions/spectra.webp
  fov_arcsec: 60
  survey: auto
# The T2 dwarf
coords:
  ra_deg: 74.332741
  dec_deg: -32.701268
  epoch_mjd: 60500.0
identifiers:
- EUCL J045719.86-324204.6
- EUCL J041852.49-325616.3
- EUCL J043726.94-544348.5
- EUCL J004054.60-542955.8
- EUCL J035219.88-472451.7
- EUCL J044252.50-362126.2
- EUCL J112717.16+730538.9
- EUCL J015128.42-435619.2
- EUCL J030246.46-540648.5
- EUCL J104141.47+723008.0
- EUCL J042223.45-513253.0
- EUCL J041146.06-314012.7
- EUCL J054756.17-351100.2
- Gaia DR4 4873791040527345536
- Gaia DR4 4870640939713515648
- Gaia DR4 4777321535278010496
- Gaia DR4 4921479436804199296
- Gaia DR4 4834657046576025216
- Gaia DR4 4866623770902423168
- Gaia DR4 1075703288319457280
- Gaia DR4 4955714105725129472
- Gaia DR4 4734813831632068736
- Gaia DR4 1077268030805578496
- Gaia DR4 4781875029540923392
- Gaia DR4 4883767218763828224
- Gaia DR4 2888522397422960000
- Gaia DR4 4834657050873544832
summary_rows:
- label: Companions
  value: 13, beside 12 stars and one pair of stars
  dim: 95 to 297 pc; 4.1 to 63 arcsec away
- label: Coolest
  value: J0457-3242, type about T2, 5,967 au from a red dwarf at 95 pc
  dim: its brightness is 0.3 mag from normal for its type at that distance
- label: Same search on shifted positions
  value: 22 moving objects within 25 arcsec of real stars, 1 beside shifted ones
  dim: for the 12 from the main sample; the T2 dwarf comes from a second sample (see Discussion)
- label: Chance matches
  value: about 0.5 expected among the 13
  dim: found by giving each object the motions of other stars in the sample
reproduce:
  files:
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/companions.csv
    label: The companions and their stars
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/chart.csv
    label: The numbers in the chart
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/positions.csv
    label: Dated positions of each companion, from the Euclid position
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/spectra.csv
    label: The Euclid spectra, in steps
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/PROTOCOL.md
    label: The rules, written before the search
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/host.py
    label: Chooses the stars
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/scan.py
    label: Searches the Euclid catalogue around real and shifted stars
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/sel.py
    label: Colour cuts
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/an.py
    label: Counts
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/motion.py
    label: First motion test
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/dates.py
    label: Date of each Euclid image
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/type_movers.py
    label: Types the moving objects and compares their brightness
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/spl.py
    label: Averages the spectra in steps
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/typ.py
    label: Finds types from spectra
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/deep.py
    label: Final motions, with VISTA
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/pick.py
    label: The published objects
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/chk.py
    label: Chance matches, and the check of the images
  - path: findings/code/euclid-dr1-13-more-ultracool-companions/pub.py
    label: Writes the tables and the picture
  repo: null
  data_inputs: "Euclid DR1 MER catalogue and combined NISP spectra (IRSA copies on AWS); Gaia DR4; NOIRLab Source Catalog DR2; VHS DR5 and CatWISE2020 (VizieR); UltracoolSheet (Zenodo 15802304)"
credit:
  observed_by: "ESA Euclid (images and spectra); ESA Gaia / DPAC; DECam via the NOIRLab Source Catalog; VISTA (VHS); WISE"
  measured_by: "Euclid Consortium (positions, brightness, spectra); Gaia DPAC (stars); motions and types measured for this entry"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. J0040-5429, J0422-5132 and J0352-4724 were already listed as lone dwarf candidates by Carnero Rosell et al. 2019"
data:
  survey: Euclid; Gaia; NOIRLab Source Catalog; VHS; CatWISE
  release: Euclid DR1; Gaia DR4; NSC DR2; VHS DR5; CatWISE2020
  usage_rules: "Public archive data; credit ESA/Euclid/Euclid Consortium, ESA/Gaia/DPAC, NASA/IPAC IRSA, NOIRLab, ESO/VISTA"
known_check:
  date: '2027-01-01'
  sources:
  - "SIMBAD (mirror) around each object"
  - "By position, each catalogue alone: Kiwy et al. 2022, Washington Double Star Catalog, Rothermich et al. 2024, dal Ponte et al. 2020, Carnero Rosell et al. 2019, Kervella et al. 2022, UltracoolSheet"
  - "By position in the tables of arXiv:2612.17138, 2604.01323, 2611.35138 and 2612.08216"
  - "Skydex (names, positions, Gaia numbers)"
  - "Not checked: the list of arXiv:2612.47151 (about 28,000 lone candidates in Euclid DR1), and ADS full text"
  result: "None was found listed as a companion. Three are in Carnero Rosell et al. 2019 as lone candidates."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/euclid-dr1-13-more-ultracool-companions/chart.csv", "x": "host_motion", "y": ["companion_motion"], "err": "error", "by": "axis"}
    mode: "scatter"
    x_label: "Motion of the star (mas/yr)"
    y_label: "Motion of the companion (mas/yr)"
    series:
      - label: "RA"
        style: points
        points:
          [[35.7, 38.3, 5.9], [-55.2, -55.7, 5.6], [19.7, 21.5, 5.4], [1.2, 1.7, 4.3], [38.2, 38, 4.9], [11.3, 12.9, 4.9], [-59.6, -55.2, 8.8], [54.5, 53.5, 3.6],
           [-28.6, -25.1, 4.2], [-50, -46.6, 6.9], [13.2, 15.7, 3.8], [88, 85, 4.6], [28.5, 24.2, 4.7]]
      - label: "Dec"
        style: points
        points:
          [[61.4, 63.3, 5.9], [-10.3, -7.3, 5.6], [56.1, 54, 5.4], [-57.3, -56.2, 4.3], [-15.6, -17.9, 4.9], [46.3, 46.4, 4.9], [-66.3, -66.7, 8.8], [62.6, 59.8, 3.6],
           [-40.8, -38.5, 4.2], [-40.8, -40.4, 6.9], [-95.7, -93.4, 3.8], [-8.5, -8.8, 4.6], [37.8, 37.6, 4.7]]
---

## Plain-language summary
Thirteen faint red objects move through space together with brighter stars, 300 to 1,000 light-years away. They are among the smallest stars and brown dwarfs. Spectra from the Euclid space telescope show the water vapour that only such cool objects have. One is a T dwarf, cool enough to be a brown dwarf with little doubt.

## Introduction
This continues our [first list of twelve](https://skydex.org/euclid-dr1-12-ultracool-companions), which stopped at 150 pc. An ultracool dwarf beside a star shares its distance and age, which are hard to measure for a lone one.

## Methods
The rules were written down before the search. The main sample is 59,537 Gaia DR4 stars at 150 to 300 pc that move faster than 40 mas/yr, each searched out to 10,000 au. The second is the nearer stars of the first list, searched farther out, from 5,000 to 20,000 au. We kept Euclid point sources with the colours and brightness of an ultracool dwarf at the distance of the star. The same search ran at positions shifted by 0.28 degrees.

Older positions, mostly from DECam, showed which objects move with their star; VISTA gave a third date for ten of the thirteen. We typed the Euclid spectra against dwarfs of known type, and required the brightness to fit the type at the distance of the star to within 1 mag.

## Results
Every object moves, by 9 to 25 sigma, and differs from the motion of its star by 1 sigma or less.

| Companion | Type from spectrum | Distance (pc) | Separation (arcsec) | Separation (au) | Host star (Gaia DR4) |
|---|---|---|---|---|---|
| J0457-3242 | T2 ± 1.4 | 95 | 62.9 | 5,967 | 4873791040527345536 |
| J0418-3256 | L6 ± 2.4 | 183 | 10.8 | 1,977 | 4870640939713515648 |
| J0437-5443 | L4 ± 1.8 | 297 | 17.2 | 5,123 | 4777321535278010496 |
| J0040-5429 | L1 ± 1.4 | 205 | 6.8 | 1,385 | 4921479436804199296 |
| J0352-4724 | L0 ± 1.4 | 202 | 21.7 | 4,386 | 4834657046576025216 |
| J0442-3621 | L0 ± 1.4 | 238 | 14.4 | 3,446 | 4866623770902423168 |
| J1127+7305 | M9 ± 1.4 | 206 | 4.8 | 980 | 1075703288319457280 |
| J0151-4356 | M9 ± 1.4 | 250 | 4.1 | 1,019 | 4955714105725129472 |
| J0302-5406 | M9 ± 1.4 | 158 | 5.0 | 784 | 4734813831632068736 |
| J1041+7230 | M9 ± 1.4 | 210 | 19.2 | 4,040 | 1077268030805578496 |
| J0422-5132 | M9 ± 1.4 | 215 | 19.5 | 4,197 | 4781875029540923392 |
| J0411-3140 | M8 ± 1.4 | 243 | 10.4 | 2,535 | 4883767218763828224 |
| J0547-3511 | M8 ± 1.4 | 166 | 4.9 | 818 | 2888522397422960000 |

J0352-4724 belongs to a pair of stars; the brighter one is Gaia DR4 4834657050873544832. El-Badry et al. (2021) list that pair, so the system has three known members.

![Euclid spectra of the companions (white) with the best-matching dwarf of known type (orange). The blue band marks water vapour.](findings/assets/euclid-dr1-13-more-ultracool-companions/spectra.webp)

## Discussion
One limit was chosen after we saw the counts. In the main sample, moving objects farther than 25 arcsec from a star were almost as common around shifted positions (7) as around real stars (13), so we left those out. Within 25 arcsec the counts are 1 and 22.

The T2 dwarf is 63 arcsec from its star, in the second sample, where real and shifted positions gave 7 and 6 moving objects. It stands out because no shifted object there is a T dwarf of the right brightness, although five of eight shifted pairs could not be typed. Its motion fits to 0.5 sigma.

Of the other moving objects near real stars, four had a brightness that disagrees with their type by 1.1 to 2.0 mag, one failed the VISTA check, one (near Gaia DR4 4873693287071831040) has a spectrum without a clear water band, and others were already known or have no usable spectrum. None of these is claimed.

J0418-3256 is the weakest by brightness, 0.99 mag brighter than expected, and its type is uncertain by 2.4. J0437-5443 has a noisy spectrum. Types M8 to L2 straddle the limit between stars and brown dwarfs, so those objects may be either. A new position for each in a few years would settle the motions.
