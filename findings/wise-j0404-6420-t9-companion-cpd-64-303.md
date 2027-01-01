---
id: wise-j0404-6420-t9-companion-cpd-64-303
name: "Hubble and Euclid confirm that the T9 dwarf WISE J0404-6420 travels with the red dwarf pair CPD-64 303"
short_description: "Images over 11 years settle a distance mismatch in a known system of two stars and a very cold brown dwarf"
claim: "Baig et al. (2024) list the T9 dwarf WISE J040443.48-642029.9 as a wide companion of the red dwarf pair CPD-64 303 AB (19.74 pc, 1,022 arcsec, about 20,200 au), with a 3.4% false-positive probability. Its published parallax is 2.7 sigma from that of the stars. We measured it again in seven Hubble and Euclid images from 2013 to 2024. The parallax is 54 +- 8 mas, against 50.65 mas for the stars. At the distance of the stars the motion is (-40.5, -50.5) +- 1.5 mas/yr, against (-39.4, -48.7) for the pair as a whole. The difference, about 0.2 km/s, is below the escape speed of about 0.27 km/s. This supports the published companion."
claim_type: confirmation
status: candidate
kind: ultracool-dwarf-companion-candidates
uat:
- T dwarfs
- Brown dwarfs
- Wide binary stars
- Substellar companion stars
- Astrometry
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/wise-j0404-6420-t9-companion-cpd-64-303/motion.webp
  fov_arcsec: 30
  survey: auto
coords:
  ra_deg: 61.180879
  dec_deg: -64.341864
  epoch_mjd: 60479.05
identifiers:
- WISE J040443.48-642029.9
- WISEA J040443.50-642030.0
- CPD-64 303
- UCAC4 130-003735
- Gaia DR4 4676145235500131456
- Gaia DR4 4676145235499604096
summary_rows:
- label: Motion of the dwarf
  value: "(-40.5, -50.5) +- 1.5 mas/yr"
  dim: this work, parallax set to that of the stars
- label: Motion of the star pair
  value: "(-39.4, -48.7) mas/yr"
  dim: Gaia DR4, mean of the two stars weighted by mass
- label: Parallax of the dwarf
  value: "54 +- 8 mas measured here; 44.8 +- 2.2 mas published"
  dim: 50.65 mas for both stars (Gaia DR4)
- label: Separation
  value: 1,022 arcsec, about 20,200 au projected
- label: Brightness
  value: "J = 19.65, W2 = 15.63"
  dim: absolute J = 18.2 and W2 = 14.2 at the distance of the stars
- label: Earlier listing
  value: system 246 of the Ultracool Dwarf Companion Catalogue
  dim: Baig et al. 2024, false-positive probability 3.4%
reproduce:
  files:
  - path: findings/code/wise-j0404-6420-t9-companion-cpd-64-303/positions.csv
    label: The dated positions, with the path expected for the stars
  - path: findings/code/wise-j0404-6420-t9-companion-cpd-64-303/pos.json
    label: Every single measurement
  - path: findings/code/wise-j0404-6420-t9-companion-cpd-64-303/PROTOCOL.md
    label: The test, written before measuring
  - path: findings/code/wise-j0404-6420-t9-companion-cpd-64-303/PROTOCOL_search.md
    label: The rules of the search
  - path: findings/code/wise-j0404-6420-t9-companion-cpd-64-303/search.py
    label: The search in which the pair came up
  - path: findings/code/wise-j0404-6420-t9-companion-cpd-64-303/tile.py
    label: Cuts out the Euclid images
  - path: findings/code/wise-j0404-6420-t9-companion-cpd-64-303/meas.py
    label: Measures the positions
  - path: findings/code/wise-j0404-6420-t9-companion-cpd-64-303/solve.py
    label: Fits motion and parallax
  - path: findings/code/wise-j0404-6420-t9-companion-cpd-64-303/fig.py
    label: Draws the picture
  repo: null
  data_inputs: "Hubble WFC3/IR images ic6f07010, ic6f08010, ic6f09010 (program 13178) and idl211010 (program 15201) from MAST; Euclid DR1 MER mosaics of tile 102008209 (IRSA copies on AWS); Gaia DR4; UltracoolSheet (Zenodo 15802304)"
credit:
  observed_by: "NASA/ESA Hubble Space Telescope (programs 13178 and 15201); ESA Euclid; ESA Gaia / DPAC"
  measured_by: "Baig et al. 2024 (companion link); Schneider et al. 2015 (discovery and type T9 of the dwarf); Kirkpatrick et al. 2021 (published parallax and motion); Gaia DPAC (stars); positions, motion and second parallax measured for this entry"
  found_by: "System: Baig et al. 2024. New measurement: Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the analysis"
data:
  survey: Hubble; Euclid; Gaia
  release: MAST; Euclid DR1; Gaia DR4
  usage_rules: "Public archive data; credit NASA/ESA/STScI, ESA/Euclid/Euclid Consortium, ESA/Gaia/DPAC, NASA/IPAC IRSA"
known_check:
  date: '2027-01-01'
  sources:
  - "Ultracool Dwarf Companion Catalogue (Baig et al. 2024, arXiv:2408.07024; GAVO table ucdc.main): lists all three objects as system 246"
  - "SIMBAD (mirror): papers on the dwarf and on both stars, by title"
  - "Kirkpatrick et al. 2024, census within 20 pc: lists CPD-64 303 as a system of two stars"
  - "Washington Double Star Catalog: lists only the two stars, as UC 1115"
  - "By position: Kiwy et al. 2022, Rothermich et al. 2024, UltracoolSheet (no companion flag)"
  - "E. Roske's public list (GitHub), Skydex, GitHub code search, Zenodo, arXiv and web search by name"
  - "Not checked: ADS full text"
  result: "The link was published by Baig et al. 2024. We found no earlier test of it with Hubble and Euclid positions."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/wise-j0404-6420-t9-companion-cpd-64-303/positions.csv", "x": "star_path_arcsec", "y": ["dwarf_arcsec"], "err": "error_arcsec", "by": "direction"}
    mode: "scatter"
    x_label: "Position expected for the motion of the stars (arcsec)"
    y_label: "Measured position of the dwarf (arcsec)"
    series:
      - label: "east"
        style: points
        points:
          [[0.5138, 0.517, 0.006], [0.5202, 0.5224, 0.006], [0.5201, 0.5197, 0.006], [0.3931, 0.3917, 0.006], [0.1342, 0.1191, 0.012]]
      - label: "north"
        style: points
        points:
          [[0.6274, 0.6324, 0.006], [0.6684, 0.6711, 0.006], [0.6683, 0.6743, 0.006], [0.373, 0.3611, 0.006], [0.1355, 0.1282, 0.012]]
---

## Plain-language summary
WISE J0404-6420 is a brown dwarf so cold that its temperature is closer to that of a planet than of a star. A 2024 catalogue lists it as a distant partner of two red dwarf stars 64 light-years from us. Its measured distance did not quite fit. Images by Hubble and Euclid over 11 years now show that it does move with the stars.

## Introduction
Baig et al. (2024) list the three objects as system 246 of their [Ultracool Dwarf Companion Catalogue](https://arxiv.org/abs/2408.07024), with a 3.4% chance that the link is false. They used the published parallax of the dwarf, 44.8 +- 2.2 mas, which is 2.7 sigma from the 50.65 mas of the stars. Two published motions of the dwarf also differ from each other by about 10 mas/yr. A more precise position record can test the link.

## Methods
The pair came up again when we compared the UltracoolSheet with Gaia DR4. We learned of the earlier listing only after measuring.

Hubble imaged the dwarf in February and April 2013 and in August 2018, and Euclid in June 2024. We placed all images on one frame with 112 to 245 background galaxies each, tied to Gaia stars. We wrote down the pass and fail limits before measuring.

## Results
![Top: the dwarf (circle) in 2013, 2018 and 2024; the dotted lines are fixed on the sky. Bottom: its positions against the path of an object with the motion and distance of the stars.](findings/assets/wise-j0404-6420-t9-companion-cpd-64-303/motion.webp)

All positions follow the path of the stars, yearly wobble included, to within about 15 mas. A fit with free distance gives a parallax of 54 +- 8 mas. Most Gaia stars in the same Hubble images fall within about 15 mas of their predicted places, which supports errors of this size.

The two stars orbit each other, so their own motions differ by 7 mas/yr. We compare with their mean, with assumed masses of 0.62 and 0.20 solar masses. The dwarf differs from it by 2.2 +- 1.5 mas/yr, or 0.2 km/s.

## Discussion
At this separation the pull of the stars can hold anything slower than about 0.27 km/s. The measured speed allows a bound orbit but does not prove one, because the radial velocity of the dwarf and its distance along the line of sight are not known well enough. The alternative is a pair of objects that formed together and are drifting apart.

The published parallax comes mainly from Spitzer images, which are less sharp. Our own parallax is less precise and is only 1.1 sigma from it, so it does not rule it out. The case for the link rests mostly on the motion.

SIMBAD lists the brighter star as type M1e. Its age is poorly known, so we give no mass for the dwarf. An age for the stars is the most useful next step, and one more Hubble or Webb image would shrink the error on the motion.
