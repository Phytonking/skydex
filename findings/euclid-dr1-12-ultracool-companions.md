---
id: euclid-dr1-12-ultracool-companions
name: "Twelve ultracool companions of nearby stars in Euclid DR1, eleven with Euclid spectra"
batch_count: 12
short_description: "Twelve faint red objects, two of them T dwarfs, travel with nearby stars; Euclid spectra show water vapour in eleven"
claim: "Twelve ultracool dwarfs in Euclid DR1 share the motion of Gaia DR4 stars at 78 to 144 pc, at projected separations of 1,270 to 4,690 au. Euclid's own public spectra show the deep water band of late M, L or T dwarfs in eleven of them, with types from about M8 to T2; the twelfth, beside a white dwarf, has no usable spectrum. The T2 and T0 dwarfs were already published as single objects with spectra; what is new is that each belongs to a star, and for the T0 dwarf E. Roske's public list (December 2026) made that link first. About one of the twelve could be a chance match. None has its own parallax or radial velocity."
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
  cutout: findings/assets/euclid-dr1-12-ultracool-companions/spectra.webp
  fov_arcsec: 60
  survey: auto
# The T2 dwarf
coords:
  ra_deg: 45.539035
  dec_deg: -52.343983
  epoch_mjd: 60500.0
identifiers:
- EUCL J032032.35-365621.8
- EUCL J030209.36-522038.3
- EUCL J051643.00-444326.6
- EUCL J031936.80-464037.5
- EUCL J060616.96-484034.5
- EUCL J043931.59-392559.6
- EUCL J091314.65+660115.1
- EUCL J094433.45+635751.6
- EUCL J044625.65-444931.0
- EUCL J034807.64-630312.0
- EUCL J032800.71-604051.3
- EUCL J060840.17-343131.2
- Gaia DR4 4854666478871104256
- Gaia DR4 4747064422686164608
- Gaia DR4 4800140043685468544
- Gaia DR4 4800140047982908544
- Gaia DR4 4846243493951342336
- Gaia DR4 5554130078010006272
- Gaia DR4 4816550155947518976
- Gaia DR4 1068595770280831104
- Gaia DR4 1063825637867364608
- Gaia DR4 4790346045078683776
- Gaia DR4 4673494003725949440
- Gaia DR4 4722721441405242112
- Gaia DR4 2886541111828450048
- Gaia DR4 2886541111829917056
summary_rows:
- label: Companions
  value: 12, beside 12 stars or close pairs
  dim: hosts at 78 to 144 pc; 10.8 to 50 arcsec away, 1,273 to 4,685 au projected
- label: Coolest
  value: J0302-5220, type T2, 1,598 au from a red star at 95 pc
  dim: type from arXiv:2611.35138, whose distance from brightness is 109 pc
- label: Second T dwarf
  value: J0516-4443, type T0, 3,893 au from a close pair at 78 pc
  dim: type from arXiv:2611.35138, whose distance from brightness is 85 pc
- label: Beside a white dwarf
  value: J0320-3656, 3,081 au from a 10,700 K white dwarf at 87 pc
  dim: brightness fits about L7 to T0; its Euclid spectrum is flagged as unusable
- label: Same search on shifted positions
  value: 20 movers beside real stars, 0 beside 30,138 shifted ones
  dim: 8 of the 20 were already known and are not claimed here
- label: Accuracy of the types
  value: within 1.4 subtypes for 68 percent
  dim: each of 123 dwarfs of known type compared with the others
reproduce:
  files:
  - path: findings/code/euclid-dr1-12-ultracool-companions/companions.csv
    label: The twelve companions and their stars
  - path: findings/code/euclid-dr1-12-ultracool-companions/chart.csv
    label: The numbers in the chart
  - path: findings/code/euclid-dr1-12-ultracool-companions/positions.csv
    label: Older positions of each companion, measured from the Euclid position
  - path: findings/code/euclid-dr1-12-ultracool-companions/spectra.csv
    label: The eleven Euclid spectra, in steps
  - path: findings/code/euclid-dr1-12-ultracool-companions/typing_test.csv
    label: Test of the types on dwarfs of known type
  - path: findings/code/euclid-dr1-12-ultracool-companions/PROTOCOL.md
    label: The rules, written before the search
  - path: findings/code/euclid-dr1-12-ultracool-companions/host.py
    label: Chooses the Gaia stars
  - path: findings/code/euclid-dr1-12-ultracool-companions/scan.py
    label: Searches the Euclid catalogue around real and shifted stars
  - path: findings/code/euclid-dr1-12-ultracool-companions/an2.py
    label: The stricter colour cuts
  - path: findings/code/euclid-dr1-12-ultracool-companions/motion.py
    label: The first motion test
  - path: findings/code/euclid-dr1-12-ultracool-companions/final.py
    label: Fits the motions with every survey
  - path: findings/code/euclid-dr1-12-ultracool-companions/dates.py
    label: Looks up the date of each Euclid image
  - path: findings/code/euclid-dr1-12-ultracool-companions/dates.json
    label: The dates, in years
  - path: findings/code/euclid-dr1-12-ultracool-companions/vcal.py
    label: Ties the VISTA positions to Gaia
  - path: findings/code/euclid-dr1-12-ultracool-companions/vcal.json
    label: The VISTA offsets, in milliarcseconds
  - path: findings/code/euclid-dr1-12-ultracool-companions/sp.py
    label: Fetches the Euclid spectra
  - path: findings/code/euclid-dr1-12-ultracool-companions/spl.py
    label: Averages the spectra in steps
  - path: findings/code/euclid-dr1-12-ultracool-companions/typ.py
    label: Finds the types and tests them
  - path: findings/code/euclid-dr1-12-ultracool-companions/tables_and_figure.py
    label: Writes the tables and the picture
  repo: null
  data_inputs: "Euclid DR1 MER catalogue and combined NISP spectra (IRSA copies on AWS, v2 spectra); Gaia DR4; NOIRLab Source Catalog DR2; VHS DR5, 2MASS and CatWISE2020 (VizieR); UltracoolSheet (Zenodo 15802304); tables of arXiv:2611.35138"
credit:
  observed_by: "ESA Euclid (images and spectra); ESA Gaia / DPAC; DECam via the NOIRLab Source Catalog; VISTA (VHS); 2MASS; WISE"
  measured_by: "Euclid Consortium (positions, brightness, spectra); Gaia DPAC (stars); the authors of arXiv:2611.35138 (types of the T2 and T0 dwarfs, which they found); motions and the other types measured for this entry"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis"
data:
  survey: Euclid; Gaia; NOIRLab Source Catalog; VHS; 2MASS; CatWISE
  release: Euclid DR1; Gaia DR4; NSC DR2; VHS DR5; CatWISE2020
  usage_rules: "Public archive data; credit ESA/Euclid/Euclid Consortium, ESA/Gaia/DPAC, NASA/IPAC IRSA, NOIRLab, ESO/VISTA"
known_check:
  date: '2027-01-01'
  sources:
  - "SIMBAD (mirror) around each object"
  - "By position: Kiwy et al. 2022, Washington Double Star Catalog, Rothermich et al. 2024, dal Ponte et al. 2020, Carnero Rosell et al. 2019, Kervella et al. 2022, UltracoolSheet"
  - "By position in the text and tables of arXiv:2612.17138 (Euclid companions of white dwarfs), 2412.04597, 2604.01323, 2611.35138, 2612.08216 and 2604.08387"
  - "Skydex (names and positions) and GitHub code search for the Gaia numbers"
  - "Not checked: the object list of arXiv:2612.47151 (about 28,000 single candidates in Euclid DR1), which may hold some of the twelve as lone objects, and ADS full text"
  result: "None was found listed as a companion. The T2 and T0 dwarfs are in arXiv:2611.35138 as single objects. Found after publication: the pair of the T0 dwarf J0516-4443 and its star was already in the list of E. Roske (GitHub, ERoske/planet-brown-dwarf-candidates, 26 December 2026). Eight other movers from the same search were already known or already visible to Gaia, and are left out."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/euclid-dr1-12-ultracool-companions/chart.csv", "x": "host_motion", "y": ["companion_motion"], "err": "error", "by": "axis"}
    mode: "scatter"
    x_label: "Motion of the star (mas/yr, Gaia DR4)"
    y_label: "Motion of the companion (mas/yr)"
    series:
      - label: "RA"
        style: points
        points:
          [[112.6, 114.3, 5.3], [15.8, 11.7, 6.8], [41.4, 42.2, 5.3], [29.3, 26.3, 5.4], [-15.4, -2.1, 9], [21.9, 21.8, 4.6], [-43.7, -40, 7.7], [-58.8, -49.9, 6.3],
           [-14, -15.6, 3.7], [66.5, 70.7, 4.2], [58.3, 59.2, 4.1], [-47.7, -50.7, 4.1]]
      - label: "Dec"
        style: points
        points:
          [[51.7, 51.1, 5.3], [37.7, 37.1, 6.8], [35, 30.3, 5.3], [-8.9, -0.4, 5.4], [-53.6, -67.1, 9], [-32.1, -32.3, 4.6], [-86.5, -89.6, 7.7], [69.7, 66.6, 6.3],
           [40.1, 40.4, 3.7], [60.3, 64.3, 4.2], [23.2, 25.9, 4.1], [65.5, 68.3, 4.1]]
---

## Plain-language summary
Twelve faint red objects travel through space in step with nearby stars, far enough out that one orbit would take tens of thousands of years or more. They are among the smallest stars and the brown dwarfs, which never became hot enough to shine as stars do. The Euclid space telescope also took a spectrum of each, and eleven of these show the strong mark of water vapour that only very cool objects have. Two are T dwarfs, cool enough to be brown dwarfs with little doubt. Another team had found those two as lone objects; we find that each has a star.

## Introduction
A companion shares the distance and age of its star. Those are hard to measure for a lone brown dwarf, so such pairs are used to test models. Chen et al. (arXiv:2612.17138) searched Euclid DR1 around white dwarfs. We found no such search around ordinary stars.

## Methods
We took 35,374 Gaia DR4 stars within about 150 pc that move faster than 30 mas/yr, and looked within 60 arcsec and 5,000 au of each for Euclid point sources with the colours and brightness of an ultracool dwarf at the star's distance. We did the same around positions shifted by 0.1 degrees. Older positions, mostly from DECam, then showed which objects move with the star. VISTA, and 2MASS for the brightest, gave further dates. Each Euclid position has the date of its own image (from IRSA), and the VISTA positions are tied to Gaia with nearby stars.

We then fetched the Euclid spectra and compared each with 123 dwarfs of known type. In a test where each known dwarf was typed from the others, 68 percent came out within 1.4 subtypes.

## Results
Twenty objects moved with real stars and none with the 30,138 shifted ones. Eight were known or visible to Gaia, including three from Kiwy et al. (2022), which leaves twelve. Each differs from standing still by 5 to 24 sigma and from its star's motion by 0 to 2.1 sigma.

| Companion | Type from spectrum | Distance (pc) | Separation (au) | Host star (Gaia DR4) |
|---|---|---|---|---|
| J0320-3656 | none | 87 | 3,081 | 4854666478871104256 |
| J0302-5220 | T2 | 95 | 1,598 | 4747064422686164608 |
| J0516-4443 | T0 | 78 | 3,893 | 4800140043685468544 |
| J0319-4640 | L1 | 128 | 2,278 | 4846243493951342336 |
| J0606-4840 | L0 | 136 | 3,045 | 5554130078010006272 |
| J0439-3925 | L2 | 138 | 4,685 | 4816550155947518976 |
| J0913+6601 | M8 | 143 | 2,018 | 1068595770280831104 |
| J0944+6357 | L3 | 142 | 3,437 | 1063825637867364608 |
| J0446-4449 | L0 | 89 | 1,825 | 4790346045078683776 |
| J0348-6303 | M9 | 111 | 1,273 | 4673494003725949440 |
| J0328-6040 | L0 | 144 | 1,553 | 4722721441405242112 |
| J0608-3431 | M9 | 131 | 1,903 | 2886541111828450048 |

Two checks are independent of the motion. For the T2 and T0 dwarfs, the distances that the other team derived from brightness (109 and 85 pc) are close to those of the stars (95 and 78 pc). Two published companions in the same search, of types L0 and L3, came out as M9.9 and L2.9.

![Euclid spectra of the companions (white) with the best-matching dwarf of known type (orange). The blue band marks water vapour.](findings/assets/euclid-dr1-12-ultracool-companions/spectra.webp)

## Discussion
We tightened the colour cuts after seeing the first counts, so the search was not fully blind. Giving the objects near shifted stars the motions of other stars produced a match in 1.2 percent of cases, or about one false pair in the whole list. The slowest pairs, J0439-3925 and J0319-4640, are the most exposed. J0606-4840 rests on a single older detection.

The types M8 to L2 straddle the limit between stars and brown dwarfs, so those objects may be either. A second Euclid or ground-based position, and a spectrum of J0320-3656, are the most useful next steps.

## Corrections

- 2027-01-01: The link between the T0 dwarf J0516-4443 and its star is not new. E. Roske, who worked with Claude, [published it on 26 December 2026](https://github.com/ERoske/planet-brown-dwarf-candidates) from Euclid and older positions. We had missed that list. Our measurement is an independent confirmation, and eleven of the twelve links remain new as far as we know.
- 2027-01-01: The first version assumed that every Euclid image was taken in mid-2024 and used the VISTA positions as published. The motions now use the real date of each image and VISTA positions tied to Gaia. The largest difference from the motion of a star fell from 2.6 to 2.1 sigma; no object was added or removed.
