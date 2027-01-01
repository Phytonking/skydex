---
id: hd-75860-not-a-runaway
name: HD 75860, a runaway star that is probably not running
short_description: "Its five-year orbit bent the old Gaia motion; the corrected motion matches its neighbours to about 2 km/s"
claim: "The blue supergiant HD 75860 (OS Vel) was listed in 2026 as a runaway from the Vela OB1 association, at 25 km/s across the sky and 31 km/s in total, from its Gaia DR3 proper motion. Gaia DR4 finds a 5.2-year orbit, and the motion of the centre of mass differs from DR3 by 1.26 mas/yr. The corrected motion agrees with the Hipparcos-to-Gaia motion over 26 years and with a group of stars around it, to about 2 km/s. Its speed across the sky falls to 13 km/s in the frame used by that paper, below the paper's limit of 15 km/s. The star is probably not a runaway."
claim_type: measurement
kind: literature-correction
uat:
- Runaway stars
- Proper motions
- Astrometric binary stars
- B supergiant stars
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 132.721797
  dec_deg: -43.751485
  epoch_mjd: 57936.0
identifiers:
- HD 75860
- HIP 43443
- Gaia DR4 5523827331394385536
- Gaia-BHOI-104
summary_rows:
- label: Speed across the sky, same method
  value: 27 km/s with DR3, 13 km/s corrected
  dim: the paper gives 25 and uses a limit of 15
- label: Speed relative to neighbouring stars
  value: 15.6 km/s with DR3, 1.6 km/s corrected
  dim: group of 13 stars within 0.2 degrees
- label: Hipparcos-to-Gaia motion, 1991-2017
  value: (-5.53, +4.37) mas/yr
  dim: corrected Gaia (-5.51, +4.32), DR3 (-6.68, +4.79)
- label: Orbit in Gaia DR4
  value: 1889 days, eccentricity 0.75
  dim: unseen companion; ESA lists it as BHOI-104, confidence 2
reproduce:
  command: python3 findings/code/hd-75860-not-a-runaway/prepare.py
  files:
  - path: findings/code/hd-75860-not-a-runaway/chart.csv
    label: The numbers in the chart
  - path: findings/code/hd-75860-not-a-runaway/prepare.py
    label: Every number on this page
  - path: findings/code/hd-75860-not-a-runaway/field.csv
    label: Gaia DR4 stars within 1 degree
  - path: findings/code/hd-75860-not-a-runaway/query.txt
    label: The archive query for that table
  - path: findings/code/hd-75860-not-a-runaway/vela_ob1_runaways_rechecked.txt
    label: The same test on the other runaways of the paper
  repo: null
  data_inputs: Gaia DR3 and DR4 (ESA archive, Gaia@AIP); Hipparcos new reduction
credit:
  observed_by: ESA Gaia / DPAC; ESA Hipparcos
  measured_by: Gaia DPAC (orbit and motions); Hipparcos new reduction (van Leeuwen 2007)
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. The runaway claim tested here is from arXiv:2604.11988."
data:
  survey: Gaia; Hipparcos
  release: Gaia DR4, Gaia DR3, Hipparcos new reduction
  usage_rules: Public archive data; credit ESA/Gaia/DPAC and ESA/Hipparcos
known_check:
  date: '2027-01-01'
  sources:
  - SIMBAD (South African mirror)
  - Washington Double Star Catalog, summary file
  - arXiv and web search
  - GitHub code search and Zenodo, by name and Gaia ID
  - Skydex, by name and Gaia ID
  result: "No earlier report that the orbit removes the runaway speed was found. The orbit is ESA's, and it is used as a test case in Skydex entry tyc-2439-790-1. The star 1.9 arcsec away has been known since 1929 (double star B 1632)."
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-75860-not-a-runaway/chart.csv", "x": "pmra", "y": ["neighbours", "dr3", "dr4", "hipparcos"]}
    mode: "scatter"
    x_label: "Motion east (mas/yr)"
    y_label: "Motion north (mas/yr)"
    series:
      - label: "Neighbouring stars"
        style: points
        points:
          [[-5.28, 4.327], [-4.431, 6.005], [-5.495, 4.335], [-5.556, 4.323], [-5.134, 4.438], [-5.209, 4.373], [-4.041, 3.408], [-5.539, 4.321],
           [-5.308, 4.355], [-4.156, 2.973], [-5.366, 4.379], [-5.274, 4.227], [-3.593, 3.121], [-5.564, 4.292], [-5.29, 4.333], [-5.507, 4.28],
           [-5.51, 4.284]]
      - label: "HD 75860, Gaia DR3"
        style: points
        points:
          [[-6.68, 4.792]]
      - label: "HD 75860, orbit removed"
        style: points
        points:
          [[-5.505, 4.323]]
      - label: "HD 75860, 1991 to 2017"
        style: points
        points:
          [[-5.528, 4.373]]
---

## Plain-language summary
A bright blue star in Vela was thought to be racing away from the place where it was born. It is really being swung around by an unseen partner, and the older Gaia data mistook part of that swing for travel. With the swing removed, it drifts along with the stars around it.

## Introduction
Runaway stars are massive stars thrown out of their birthplace by a close encounter or by a partner that exploded. A [2026 study of Vela OB1](https://arxiv.org/abs/2604.11988) used Gaia DR3 to list HD 75860 as one, and traced it back to a cluster it would have left 1.2 million years ago. DR3 treated the star as single.

## Methods
- We compared three motions: Gaia DR3, the centre of mass from the DR4 orbit, and the change in position between Hipparcos (1991) and Gaia (2017). Over 26 years the swing nearly averages out.
- We compared them with Gaia DR4 stars within 0.2 degrees and within 0.05 mas of its parallax.
- We recomputed speeds the way the paper does (Galactic rotation and solar motion removed). Our DR3 values match the paper's to about 5 km/s or better for the 24 runaways we could match.

## Results

| Motion (mas/yr) | East | North | Neighbours within 0.3 mas/yr |
|---|---|---|---|
| Gaia DR3 | -6.68 | +4.79 | 0 of 22 |
| Gaia DR4, centre of mass | -5.51 | +4.32 | 11 of 22 |
| Hipparcos to Gaia | -5.53 | +4.37 | not counted |

- **Warning sign in DR3:** the star's fit-quality number (RUWE) was 2.50. Values above 1.4 usually mean trouble, often a hidden partner.
- **The wide neighbour moves with it:** the star 1.9 arcsec away (B 1632 B) has the same distance within the errors and differs by 1.7 km/s. It may be bound, or both may belong to the same young group.
- **The other runaways hold up:** of 24 in the paper that we rechecked, two more shift by over 5 km/s (CD-44 4865 and CD-47 4564). Neither had passed the limit on sky motion alone.
- **Other lists hold up too:** in 566 stars from three other lists of runaway, O-type and bow-shock stars, only HR Car changes by more than 10 km/s. We did not study it further.

## Discussion
- **The speed toward or away from us is still open.** The paper's 31 km/s includes a radial velocity of 16.8 km/s. The Gaia orbit predicts swings of about 38 km/s either way, so one measurement does not give the true value. Spectra spread over the five-year orbit would settle it.
- **A possible bow shock** was reported around the star. Gas flowing past it in the surrounding cloud could also shape one. We did not examine it.
- **The orbit covers about one turn** in the Gaia data, and ESA gives it its second confidence level. The Hipparcos comparison supports the corrected motion, and does not depend on the details of the orbit.
- HD 75860 was noticed while searching for something else, so it says nothing about how common such cases are.
- Claude Code (Anthropic) did this analysis, and no astronomer has checked it.
