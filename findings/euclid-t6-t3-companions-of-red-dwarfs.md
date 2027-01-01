---
id: euclid-t6-t3-companions-of-red-dwarfs
name: "Two cold brown dwarfs from Euclid belong to red dwarf stars, and a third may belong to a brighter star"
batch_count: 3
short_description: "A T6 brown dwarf moves with the red dwarf LEHPM 3403 at 64 pc, and a T2 with another red dwarf at 92 pc"
claim: "Two T dwarfs found in Euclid spectra by Dominguez-Tagle et al. (arXiv:2611.35138) share the motion of nearby red dwarfs. J0334-5104 (T6) moves with LEHPM 3403 at 63.7 pc, 57 arcsec or 3,600 au away in projection. J0134-5640 (T2, uncertain) moves with Gaia DR4 4909954665159764352 at 92.4 pc, 83 arcsec or 7,690 au away. A weaker third case is J0436-6404 (L3) and TYC 8884-705-1 at 121 pc, 19,500 au apart. The dwarfs were known as single objects; the links to the stars are new. No radial velocity or parallax of the dwarfs exists."
claim_type: new discovery
status: candidate
kind: ultracool-dwarf-companion-candidates
uat:
- T dwarfs
- Brown dwarfs
- Wide binary stars
- Substellar companion stars
- Proper motions
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/euclid-t6-t3-companions-of-red-dwarfs/motion_and_spectra.webp
  fov_arcsec: 60
  survey: auto
# The T6 dwarf
coords:
  ra_deg: 53.736191
  dec_deg: -51.072851
  epoch_mjd: 60508.0
identifiers:
- EUCL J033456.685-510422.26
- EUCL J013454.088-564059.09
- EUCL J043604.335-640458.21
- LEHPM 3403
- Gaia DR4 4736523645228631936
- Gaia DR4 4909954665159764352
- TYC 8884-705-1
- Gaia DR4 4675351353745326080
summary_rows:
- label: J0334-5104 (T6) and LEHPM 3403
  value: "moved 1.71 and 1.11 arcsec in 12.0 years; the star predicts 1.76 and 1.16"
  dim: "west and south, each +- 0.1; 63.7 pc, 3,602 au"
- label: J0134-5640 (T2, uncertain) and a red dwarf
  value: "moved 1.35 and 1.11 arcsec in 11.9 years; the star predicts 1.32 and 1.06"
  dim: "east and south, each +- 0.15; 92.4 pc, 7,693 au"
- label: J0436-6404 (L3) and TYC 8884-705-1
  value: "moved 0.10 and 0.71 arcsec in 9.6 years; the star predicts 0.07 and 0.67"
  dim: "west and south; weaker, because slow motions like this are common"
- label: Accidental match
  value: "0.3 percent per pair for stars faster than 100 mas/yr"
  dim: "22 such pairs tested, so 0.07 expected; two found"
- label: Distance from brightness
  value: "69, 132 and 157 pc (arXiv:2611.35138)"
  dim: "stars at 64, 92 and 121 pc"
reproduce:
  files:
  - path: findings/code/euclid-t6-t3-companions-of-red-dwarfs/shifts.csv
    label: Measured and expected shifts
  - path: findings/code/euclid-t6-t3-companions-of-red-dwarfs/spectra.csv
    label: The three Euclid spectra, in steps
  - path: findings/code/euclid-t6-t3-companions-of-red-dwarfs/m.py
    label: Pairs the published dwarfs with Gaia stars and collects old positions
  - path: findings/code/euclid-t6-t3-companions-of-red-dwarfs/rel.py
    label: Ties each old position to Gaia and measures the shifts and types
  - path: findings/code/euclid-t6-t3-companions-of-red-dwarfs/luck.py
    label: The rate of accidental matches
  - path: findings/code/euclid-t6-t3-companions-of-red-dwarfs/dates.py
    label: Looks up the date of each Euclid image
  - path: findings/code/euclid-t6-t3-companions-of-red-dwarfs/spl.py
    label: Averages the spectra in steps
  - path: findings/code/euclid-t6-t3-companions-of-red-dwarfs/typ.py
    label: Compares a spectrum with dwarfs of known type
  - path: findings/code/euclid-t6-t3-companions-of-red-dwarfs/figure.py
    label: Draws the picture
  repo: null
  data_inputs: "Tables of arXiv:2611.35138; Gaia DR4; VHS DR5 (VizieR); DECam detections in the NOIRLab Source Catalog DR2; DES DR2 (VizieR, first version only); Euclid DR1 combined spectra and image dates (IRSA)"
credit:
  observed_by: "ESA Euclid (images and spectra); ESA Gaia / DPAC; VISTA (VHS); Dark Energy Survey"
  measured_by: "C. Dominguez-Tagle and co-authors, arXiv:2611.35138 (discovery, types and brightness distances of the three dwarfs); Gaia DPAC (stars); shifts measured for this entry"
  found_by: "The dwarfs: Dominguez-Tagle and co-authors. Their link to the stars: Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis"
data:
  survey: Euclid; Gaia; VHS; DES
  release: Euclid DR1; Gaia DR4; VHS DR5; DES DR2
  usage_rules: "Public archive data; credit ESA/Euclid/Euclid Consortium, ESA/Gaia/DPAC, NASA/IPAC IRSA, ESO/VISTA, DES/NOIRLab"
known_check:
  date: '2027-01-01'
  sources:
  - "Text of arXiv:2611.35138, which lists six possible binaries; none is one of these"
  - "SIMBAD (mirror) around the dwarfs and the stars"
  - "By position: Kiwy et al. 2022, Washington Double Star Catalog, Rothermich et al. 2024, dal Ponte et al. 2020, Carnero Rosell et al. 2019, Best et al. 2021"
  - "UltracoolSheet and the tables of arXiv:2604.01323, 2412.04597, 2612.17138, 2612.08216"
  - "Skydex, GitHub code search and web search for the names"
  - "Not checked: ADS full text, and the object list of arXiv:2612.47151"
  result: "No earlier link between these dwarfs and the stars was found."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/euclid-t6-t3-companions-of-red-dwarfs/shifts.csv", "x": "expected_shift_arcsec", "y": ["measured_shift_arcsec"], "err": "error_arcsec", "by": "name"}
    mode: "scatter"
    x_label: "Shift predicted by the star (arcsec)"
    y_label: "Measured shift of the dwarf (arcsec)"
    series:
      - label: "J0334-5104"
        style: points
        points:
          [[-1.764, -1.71, 0.1], [-1.574, -1.615, 0.1], [-0.985, -1.046, 0.1], [-1.162, -1.106, 0.1], [-1.037, -0.973, 0.1], [-0.649, -0.624, 0.1]]
      - label: "J0134-5640"
        style: points
        points:
          [[1.322, 1.345, 0.15], [-1.058, -1.107, 0.15]]
      - label: "J0436-6404"
        style: points
        points:
          [[-0.067, -0.099, 0.1], [-0.071, -0.083, 0.1], [-0.666, -0.714, 0.1], [-0.7, -0.646, 0.1]]
---

## Plain-language summary
Brown dwarfs are balls of gas too small to shine as stars do. Another team recently found many of them in spectra from the Euclid space telescope, as lone objects. We checked whether any of them travels with a nearby star. Two very cold ones do: over twelve years each crossed the sky by nearly two arcseconds, in the same direction and by the same amount as a red dwarf star close by. A third, warmer one probably does too.

## Introduction
The age and distance of a lone brown dwarf are hard to measure. A companion star supplies both, so such pairs are used to test models of how brown dwarfs cool. Few T dwarfs are known beside stars.

## Methods
Dominguez-Tagle et al. list the types and brightness distances of hundreds of L and T dwarfs in Euclid DR1. We paired them with Gaia DR4 stars within about 150 pc that lie within 20,000 au in projection and at a similar distance: 51 pairs. We then looked up each dwarf in VISTA and DECam catalogues, which saw it 7 to 12 years earlier. VISTA positions are off by 0.1 to 0.2 arcsec in these fields, so we tied them to Gaia with the 212 to 422 nearest stars.

## Results
Of the 51 pairs, two fast ones and one slow one move together, besides two that we [published earlier](https://skydex.org/euclid-dr1-12-ultracool-companions).

![Top: shift of each dwarf (dots) against the path of its star (lines). Bottom: Euclid spectra (white) with the best-matching known dwarf (orange); blue marks water, purple marks methane in T dwarfs.](findings/assets/euclid-t6-t3-companions-of-red-dwarfs/motion_and_spectra.webp)

The Euclid spectrum of J0334-5104 has the strong water and methane bands of a T6 dwarf, and we find the same type by comparing it with known dwarfs. Its J of 18.87 gives an absolute magnitude of 14.8 at the distance of LEHPM 3403, normal for a T6. For J0134-5640 we find about T3, and for J0436-6404 about L4.

To estimate luck, we compared every dwarf with the motions of stars it is not beside. At more than 100 mas/yr, 0.3 percent of such pairs agree within 15 mas/yr. At 60 to 80 mas/yr it is 1.2 percent, or about 0.1 accidental match in the seven slow pairs.

## Discussion
J0334-5104 is the firmest case, seen at four dates (2012, 2013, 2017 and 2024) and at the expected brightness. J0134-5640 rests on a single faint VISTA detection (J = 19.94 +- 0.13), and is 0.6 to 0.8 magnitudes fainter than a normal T2 or T3 would be at 92 pc. It may be of later type, or the match may be accidental. The third pair is so wide that it would be easily pulled apart, and may be two objects that only share a motion. One more position of J0134-5640 would settle its case.

## Corrections

- 2027-01-01: The first version used Dark Energy Survey positions without an exact date. They are replaced by dated DECam detections: two for J0334-5104 (2013.87 and 2017.86) and a mean of 26 for J0436-6404 (2014.36). Both dwarfs still match their stars.
