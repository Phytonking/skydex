---
id: cwise-j0730-l6-dwarf-companion-red-dwarf
name: "A red dwarf 58 parsecs away has a brown dwarf companion of about type L6"
short_description: "A brown dwarf candidate listed as a lone object moves with the red dwarf UCAC4 126-011765, 28 arcseconds away"
claim: "The L dwarf candidate CWISE J073013.33-644958.7 is a likely companion of the red dwarf UCAC4 126-011765 (Gaia DR4 5287614712912700160) at 58.5 pc, 27.6 arcsec or 1,615 au away in projection. Backyard Worlds (Schneider et al. 2026) found the object, measured its motion, (-37.0, 89.6) +- 5.6 mas/yr, and estimated type L6.5 and a distance of 52 to 64 pc, without naming a star. Gaia DR4 gives the star a motion of (-33.7, 92.6) mas/yr. The link is new. Neither a spectrum nor a parallax of the object exists."
claim_type: new discovery
status: candidate
kind: ultracool-dwarf-companion-candidates
uat:
- L dwarfs
- Brown dwarfs
- Wide binary stars
- Substellar companion stars
- Proper motions
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/cwise-j0730-l6-dwarf-companion-red-dwarf/pair.webp
  fov_arcsec: 90
  survey: auto
coords:
  ra_deg: 112.555542
  dec_deg: -64.832972
  epoch_mjd: 57117.9
identifiers:
- CWISE J073013.33-644958.7
- UCAC4 126-011765
- Gaia DR4 5287614712912700160
summary_rows:
- label: Motion of the dwarf
  value: "(-37.0, 89.6) +- 5.6 mas/yr"
  dim: Schneider et al. 2026
- label: Motion of the star
  value: "(-33.7, 92.6) mas/yr"
  dim: Gaia DR4; the two differ by 0.7 sigma
- label: Distance
  value: 58.5 pc for the star; 52 and 64 pc estimated for the dwarf
  dim: Gaia DR4 parallax 17.10 +- 0.16 mas; dwarf from its W2 and J brightness
- label: Separation
  value: 27.6 arcsec, 1,615 au projected
- label: Chance
  value: about 0.24 false pairs expected within 3,000 au among all 3,086 dwarfs
  dim: 11 real matches found there, 9 of them already listed by the paper and one the dwarf itself in Gaia
reproduce:
  files:
  - path: findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/positions.csv
    label: Dated shifts of the dwarf, with the shift of the star
  - path: findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/all_matches.csv
    label: Every match in the search, known ones included
  - path: findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/PROTOCOL.md
    label: The rules, written before the search
  - path: findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/host.py
    label: Downloads the nearby Gaia stars
  - path: findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/rest.py
    label: Downloads the stars around the remaining dwarfs
  - path: findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/rest_cell.py
    label: File names of the sky cells
  - path: findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/m.py
    label: Matches dwarfs to stars and counts chance pairs
  - path: findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/fit.py
    label: Our own fit of the motion
  - path: findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/fig.py
    label: Draws the picture
  repo: null
  data_inputs: "Table 1 of arXiv:2604.01323; Gaia DR4; single detections in the NOIRLab Source Catalog DR2; VHS DR5; CatWISE2020"
credit:
  observed_by: "WISE; VISTA (VHS); DECam via the NOIRLab Source Catalog; ESA Gaia / DPAC"
  measured_by: "Schneider et al. 2026 (arXiv:2604.01323): motion, type and distance of the dwarf; Gaia DPAC: star; second motion fit for this entry"
  found_by: "The object: the Backyard Worlds: Planet 9 project. Its link to the star: Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis"
data:
  survey: Gaia; CatWISE; VHS; NOIRLab Source Catalog
  release: Gaia DR4; CatWISE2020; VHS DR5; NSC DR2
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC, NASA WISE, ESO/VISTA, NOIRLab"
known_check:
  date: '2027-01-01'
  sources:
  - "arXiv:2604.01323: in Table 1, not among the systems of its companion table"
  - "SIMBAD (mirror): nothing at the dwarf; the star has no listed companion"
  - "By position: Kiwy et al. 2022, Rothermich et al. 2024, Washington Double Star Catalog, Kervella et al. 2022"
  - "The public list of E. Roske (GitHub, ERoske/planet-brown-dwarf-candidates), Skydex, GitHub code search and web search"
  - "Not checked: ADS full text"
  result: "No earlier link between the two was found."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/cwise-j0730-l6-dwarf-companion-red-dwarf/positions.csv", "x": "star_shift_arcsec", "y": ["measured_shift_arcsec"], "err": "error_arcsec", "by": "direction"}
    mode: "scatter"
    x_label: "Shift of the star (arcsec)"
    y_label: "Shift of the dwarf (arcsec)"
    series:
      - label: "east"
        style: points
        points:
          [[-0.0087, 0.0165, 0.046], [-0.0683, -0.0512, 0.045], [0.0318, 0.0719, 0.061], [0.0318, 0.0557, 0.23], [0.0318, 0.0136, 0.08], [0.0318, -0.0026, 0.041], [0.0318, 0.0534, 0.064], [0.0318, 0.0035, 0.072],
           [0.0318, 0.005, 0.04], [0.0318, -0.0236, 0.071], [0.0318, 0.0161, 0.055], [0.0318, 0.0554, 0.135], [0.0318, -0.0087, 0.041]]
      - label: "north"
        style: points
        points:
          [[0.024, 0.0467, 0.046], [0.1876, 0.1986, 0.045], [-0.0875, -0.1028, 0.061], [-0.0875, -0.1259, 0.23], [-0.0875, -0.1433, 0.08], [-0.0875, -0.1171, 0.041], [-0.0875, -0.1378, 0.064], [-0.0875, -0.111, 0.072],
           [-0.0875, -0.1367, 0.04], [-0.0875, -0.1443, 0.071], [-0.0875, -0.1014, 0.055], [-0.0875, -0.1523, 0.135], [-0.0875, -0.1135, 0.041]]
---

## Plain-language summary
A very faint, very cool object moves across the sky together with a red dwarf star 190 light-years away. The Backyard Worlds project had listed it as a loner. It is probably a brown dwarf: an object between a planet and a star. At this distance from the star, one orbit would take about 100,000 years.

## Introduction
Backyard Worlds volunteers and astronomers published about 3,000 L and T dwarf candidates in 2026, and named stars for 28 of them by looking at images. We tested the whole list against Gaia DR4.

## Methods
For each of the 3,086 objects we looked for Gaia DR4 stars within about 140 pc whose motion, distance and position fit a pair. We repeated this at shifted positions to count chance pairs. The rules were written down first.

## Results
Within 3,000 au the search found 11 matches, where chance gives 0.24. The paper already lists nine of them. One more is the dwarf itself, seen by Gaia. The last is this pair.

![Left: the dwarf (circle) and its star (square), 90 arcsec wide. Right: dated positions of the dwarf against the motion of the star.](findings/assets/cwise-j0730-l6-dwarf-companion-red-dwarf/pair.webp)

Our own fit, from DECam in 2014, WISE, and VISTA in 2017, gives (-18, 110) +- 16 mas/yr. It is less precise than the published motion and agrees with the star to 1.5 sigma.

At the distance of the star, the absolute magnitudes of the dwarf are 14.1 in J and 12.1 in Ks. Those are normal for its estimated type.

## Discussion
The same search found other pairs that we do not claim. V889 Herculis and HD 10611 each have such a companion, and [E. Roske's list](https://github.com/ERoske/planet-brown-dwarf-candidates) had both first. CWISE J230802.45-453709.2 is [already on Skydex](https://skydex.org/decam-gaia-faint-l-dwarf-companions). Three wider matches failed a closer look at their motion or had too little data.

Gaia fits the star poorly as a single star (RUWE 3.1), so it may be a close pair itself, and its distance may be slightly off. A spectrum of the dwarf would confirm its type, and one more image now would sharpen its motion.
