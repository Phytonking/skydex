---
id: tess-independent-search-planet-candidates-2026
name: 8 planet candidates from an independent TESS search
batch_count: 8
short_description: "8 possible planets, 2.6 to 3.9 times as wide as Earth, with years of about 20 to 63 days"
claim: An independent search of TESS-SPOC light curves gives 8 transiting planet candidates with periods of 20 to 63 days and radii of 2.6 to 3.9 Earths, each with at least seven transits.
claim_type: new discovery
kind: exoplanet
uat:
  - Exoplanets
  - Transit photometry
moving: false
discoverer: "Maxim Brochin (@Brochin5671)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 90
  survey: dss2
coords:
  ra_deg: 86.9228
  dec_deg: -62.44962
  epoch_mjd: null
identifiers:
  - "TIC 149600256"
  - "Gaia DR3 4758352318295855872"
  - "TIC 154906775"
  - "Gaia DR3 1726573971070248960"
  - "TYC 4637-584-1"
  - "TIC 229616260"
  - "Gaia DR3 2265845357472872192"
  - "TIC 459981676"
  - "Gaia DR3 1631179169717075712"
  - "TYC 4194-992-1"
  - "TIC 264402311"
  - "Gaia DR3 2284717375052468352"
  - "BD+77 824"
  - "TYC 4603-672-1"
  - "TIC 356699892"
  - "Gaia DR3 1635779736822723968"
  - "TYC 4197-675-1"
  - "TIC 140864913"
  - "Gaia DR3 552153092834694912"
  - "TYC 4515-1682-1"
  - "TIC 424426625"
  - "Gaia DR3 2292689036215088640"
summary_rows:
  - label: paper
    value: "https://doi.org/10.5281/zenodo.25845100"
  - label: shown here
    value: "TIC 149600256"
    dim: "15 transits"
  - label: period
    value: "31.54 d"
  - label: radius
    value: "3.9 Earths"
    dim: "if the transit is on this star"
  - label: next transit
    value: "2027-01-20 20:14 UTC"
    dim: "±1.9 h"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tess-independent-search-planet-candidates-2026/transit.csv", "x": "hours", "y": ["brightness"], "line": ["model"], "err": "error"}
    mode: "scatter"
    x_label: "Hours from mid-transit"
    y_label: "Change in brightness (ppm)"
    series:
      - label: "Measured"
        style: points
        points:
          [[-11.9, 125.2, 154.2], [-11.08, -40.5, 141.6], [-10.26, -159, 164], [-9.44, 42.8, 145.3], [-8.62, 154.9, 159.6], [-7.8, -135.4, 135.5], [-6.98, 96.6, 164], [-6.16, 242, 161.3],
           [-5.34, -49.2, 190.6], [-4.51, -0.8, 137], [-3.69, 27.5, 125.1], [-2.87, 42.8, 166.1], [-2.05, -801.7, 165.4], [-1.23, -1000.5, 151.2], [-0.41, -934.5, 121.6], [0.41, -1106.4, 162.9],
           [1.23, -1070.5, 159.1], [2.05, -1248.8, 138.2], [2.87, -233.1, 149.4], [3.69, -163.9, 138.4], [4.51, -39.4, 156.6], [5.34, 141.6, 142.2], [6.16, -146.3, 147.5], [6.98, 137.5, 137.3],
           [7.8, 50.1, 156.3], [8.62, -30.5, 149], [9.44, 109.9, 140.8], [10.26, 141.2, 165.1], [11.08, -249.7, 122.5], [11.9, 259.9, 170.8]]
      - label: "Transit model"
        style: line
        points:
          [[-12.95, 0], [-2.59, 0], [-2.37, -743], [-2.27, -984.4], [2.27, -984.4], [2.37, -743], [2.59, 0], [12.95, 0]]
reproduce:
  command: null
  files:
    - path: findings/code/tess-independent-search-planet-candidates-2026/transit.csv
      label: The numbers in the chart
    - path: findings/code/tess-independent-search-planet-candidates-2026/candidates.csv
      label: All 8 candidates, with next transits
    - path: findings/code/tess-independent-search-planet-candidates-2026/rediscoveries.csv
      label: Independent rediscoveries, with who published each first
  repo: https://github.com/Brochin5671/dipscan/tree/v1.2.1
  data_inputs: "TESS-SPOC light curves, sectors 1 to 86, from MAST"
credit:
  observed_by: "NASA TESS mission"
  measured_by: "Maxim Brochin, from TESS-SPOC light curves"
  found_by: "Maxim Brochin"
data:
  survey: "TESS"
  release: "TESS-SPOC light curves, sectors 1 to 86 (MAST)"
  usage_rules: "Public data"
known_check:
  date: "2026-12-31"
  sources: ["ExoFOP", "Zenodo", "GitHub", "Skydex", "SIMBAD", "arXiv", "OpenAlex", "Planet Hunters TESS forum"]
  result: "No earlier claim found for these signals. Signals others published first are listed with credit in the paper."
reported_to: "Zenodo, https://doi.org/10.5281/zenodo.25845100"
---

## Plain-language summary
These are 8 stars that dim a little at regular times, which could be planets passing in front of them. If they are real, the planets are 2.6 to 3.9 times as wide as Earth, and each goes around its star in 20 to 63 days. The full paper is on Zenodo: [doi.org/10.5281/zenodo.25845100](https://doi.org/10.5281/zenodo.25845100).

## Introduction
TESS watches most of the sky for about 27 days at a time, so planets with periods like these show few transits and are easily missed. I made DipScan, a custom program that searches for them automatically.

## Methods
I searched 91,880 stars in TESS-SPOC sectors 1 to 86. DipScan finds repeating transits with the Transit Least Squares 2.0 library, for periods of 10 to 200 days. I took out likely eclipsing binaries and listed objects, then judged each signal by eye without the star's name, with artificial signals mixed in (32 of 34 judged correctly). Every candidate passed LEO-vetter and TRICERATOPS (false positive probability under 50%, and under 10% for a nearby star).

As a control, 10 of 2,512 light curves with no planet gave a signal, before judging. Claude (Anthropic) was used to assist with the analysis. I did all of the visual vetting.

## Results
| Star | Period (days) | Radius (Earths) | Transits | FPP | Next transit (UTC) |
|---|---|---|---|---|---|
| TIC 149600256 | 31.54 | 3.9 | 15 | 0.8% | 2027-01-20 20:14 |
| TIC 154906775 | 38.93 | 3.6 | 7 | 1.1% | 2027-01-23 22:49 |
| TIC 229616260 | 63.39 | 2.8 | 10 | 1.6% | 2027-02-07 12:37 |
| TIC 459981676 | 27.42 | 3.1 | 23 | 1.8% | 2027-01-14 16:54 |
| TIC 264402311 | 19.65 | 2.6 | 15 | 2.1% | 2027-01-11 11:24 |
| TIC 356699892 | 48.55 | 2.8 | 15 | 2.8% | 2027-02-03 00:08 |
| TIC 140864913 | 29.28 | 2.8 | 7 | 2.8% | 2027-01-18 22:33 |
| TIC 424426625 | 54.82 | 2.8 | 16 | 7.3% | 2027-01-24 19:54 |

FPP is the false positive probability from TRICERATOPS. The chart shows TIC 149600256, which dims by 0.10% for 5.2 hours every 31.54 days. That is a radius of 3.9 Earths, and its false positive probability is 0.8%.

I also found 18 signals that others had published first. They are independent rediscoveries, and the attached list credits each one. The paper also has 8 weaker candidates.

## Discussion
None of these is confirmed. The other 123,319 stars gave [2 more candidates](https://skydex.org/tess-independent-search-2-more-candidates-2027). The false positive probabilities run between 0.8% and 7%, and they do not count noise, so some may be eclipsing binaries or noise. Gaia sees two images of TIC 140864913, and TIC 149600256 has another candidate at 11.50 days (Singh, GitHub). The probabilities use no high-resolution imaging, which would rule out close companion stars. Observing the next transit of each from the ground would show whether it repeats on time and on the right star.

## Corrections
- **2027-01-01:** The control now counts only stars like the ones searched here. It was 7 of 2,992 light curves, which mixed in stars of the second search. At the new rate, about 370 of the signals found before judging may be noise, not about 200 as version 1 of the paper said.
- **2027-01-01:** Gaia DR4 gives TIC 235935861, one of the paper's weaker candidates, a possible orbit of 2.38 days. It does not match the transits.
- **2027-01-01:** I tested TIC 149600256 on TESS sectors 87 to 98, kept aside until then. The star dimmed at the predicted times, but random times matched too often (43%), so the test neither supports nor rules it out.
- **2027-01-02:** Naelis [published](https://github.com/NaelisSegal/planet-search) two of the listed rediscoveries first: HIP 98645 (TIC 233297754) on 2026-12-27 and TIC 315906324 on 2026-12-30. The attached list now credits them.
- **2027-01-02:** TIC 229616260 is weaker than I reported. In five sectors I had not searched, [Naelis found](https://skydex.org/tess-independent-search-planet-candidates-2026#followup-eight-candidates-checked) shallower dips, 0.027 ± 0.019% deep against 0.087 ± 0.012% in the searched ones, and I get the same numbers with their code. The light in sector 73 drifts too much to use. Without it, my own measurement gives 0.037 ± 0.024% against 0.091 ± 0.021%. This does not rule the candidate out.

Version 2 of the paper has the corrections of 2027-01-01, and its next version will have the rest. All 8 candidates stay. Thank you to Naelis for checking them.
