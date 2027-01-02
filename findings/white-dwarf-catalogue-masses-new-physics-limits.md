---
id: white-dwarf-catalogue-masses-new-physics-limits
name: "Catalogue White Dwarf Masses in Four Limits on New Physics"
short_description: "Two of the four papers say their values are not independent; a simulation shows how little a changed radius would show"
claim: "Four papers bound new physics with white dwarf masses, radii or surface gravities that rest on a standard mass-radius relation; two of them say themselves that their masses or radii are not independent. In a simulation of the three catalogue methods, changing the true radii by 2 to 10 percent leaves under 1 percent of the change in the median star's mass and radius pair. This follows from how the masses are made."
claim_type: audit
kind: literature-correction
uat:
  - "White dwarf stars"
  - "Stellar radii"
  - "Stellar masses"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-02"
identifiers:
  - "arXiv:2301.07645"
  - "arXiv:2310.06050"
  - "arXiv:2508.21541"
  - "arXiv:2612.17622"
summary_rows:
  - label: "Change left in the pairs"
    value: "under 1%"
    dim: "of the planted change, median star, catalogue masses"
  - label: "Change left in the radius"
    value: "99 to 105%"
    dim: "radius comes from brightness and distance"
  - label: "Catalogue mass error"
    value: "-0.03 to -0.04"
    dim: "solar masses, for radii 5% larger"
  - label: "Control"
    value: "126 of 126"
    dim: "second run, line fixed first; the first line (90 to 110%) passed 21 of 24"
reproduce:
  command: "python3 findings/code/white-dwarf-catalogue-masses-new-physics-limits/check.py"
  files:
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/check.py
      label: "Reruns the simulation and checks its main numbers (Python, numpy, scipy)"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/experiment.py
      label: "The simulation"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/results.json
      label: "All 24 runs and the eclipsing star means"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/catalogue_rows.csv
      label: "Temperature, mass and radius rows from the three catalogues"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/parsons2017.csv
      label: "Table 2 of Parsons et al. 2017"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/rules.md
      label: "Pass lines written before the main run"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/second_run.py
      label: "The second run, separate code"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/second_run_rules.md
      label: "Pass lines written before the second run"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/second_run.json
      label: "All 126 second runs"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/white-dwarf-catalogue-masses-new-physics-limits/build.py
      label: "Writes the chart numbers"
  data_inputs: "VizieR J/MNRAS/480/4505, J/MNRAS/508/3877 and J/MNRAS/518/5106; Parsons et al. 2017, Table 2; arXiv full texts of the four papers"
credit:
  observed_by: "Gaia; the observers of the eclipsing binaries compiled by Parsons et al."
  measured_by: "Jiménez-Esteban et al. 2018 and 2023; Gentile Fusillo et al. 2021; Parsons et al. 2017"
  found_by: "Comparison and simulation by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia white dwarf catalogues; published eclipsing binaries"
  release: "Gaia DR2, EDR3 and DR3 catalogues as published"
  usage_rules: "Published catalogue values, credited above."
known_check:
  date: "2027-01-02"
  sources:
    - "Skydex index, 2027-01-02"
    - "arXiv topic queries and Zenodo searches, 2027-01-02"
    - "OpenAlex lists of papers citing the four, and a web search for errata and replies"
    - "Not opened: NASA ADS"
  result: "We found no published statement of this for 2301.07645 or 2508.21541. The other two papers say themselves that their masses or radii are not independent. That catalogue masses rest on the relation is stated by Gentile Fusillo et al. 2021. Magano et al. 2017 made a similar test with independently obtained masses and radii."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/white-dwarf-catalogue-masses-new-physics-limits/chart.csv", "x": "planted", "y": ["seen"], "by": "kind"}
    mode: "scatter"
    x_label: "Planted radius change (percent)"
    y_label: "Change seen in mass and radius pairs (percent)"
    series:
      - label: "Independent mass"
        style: points
        points:
          [[2, 2.001], [5, 5.002], [10, 10.001], [2, 2.0], [5, 5.004], [10, 10.007], [2, 1.967], [5, 4.968], [10, 9.858]]
      - label: "Catalogue mass"
        style: points
        points:
          [[2, -0.0], [5, 0.0], [10, -0.0], [2, -0.0], [5, -0.0], [10, -0.0], [2, 0.001], [5, -0.0], [10, -0.003]]
---

## Plain-language summary

Two of the four papers, arXiv:2310.06050 and arXiv:2612.17622, say themselves that their masses or radii are not independent. A white dwarf's brightness and distance give its size. The catalogues then assume how mass and size are related to get its mass, so the two together can hardly show a different relation.

## Introduction

Three of the four papers compare catalogue masses with radii. 2612.17622 compares masses with surface gravities, both of which rest on the relation. Magano et al. ([2017](https://arxiv.org/abs/1710.05828)) made a similar test with twelve white dwarfs whose masses and radii had been obtained independently.

## Methods

We made 5,000 artificial white dwarfs with true radii 2, 5 or 10 percent larger than standard, or changed by an amount that depends on mass (about 5 percent smaller). Each got a mass the way each catalogue assigns one, with and without noise. The artificial masses stop at 1.15 solar masses. The six stars of 2612.17622 (1.24 to 1.38) lie above, where the catalogue rows are too few to test.

## Results

| Paper | Masses from | What the paper says |
|---|---|---|
| [2301.07645](https://arxiv.org/abs/2301.07645) | Jiménez-Esteban et al. 2018: cooling sequences | Sec. III uses the catalogue values; we found no note that the masses follow the relation |
| [2310.06050](https://arxiv.org/abs/2310.06050) | Gentile Fusillo et al. 2021: fit with a standard relation | Sec. 3: the radii are not independently measured; it drops the mass term |
| [2508.21541](https://arxiv.org/abs/2508.21541) | Jiménez-Esteban et al. 2023: colour and brightness in models | Sec. 2 calls them spectroscopically inferred masses |
| [2612.17622](https://arxiv.org/abs/2612.17622) | Gentile Fusillo et al. 2021 | Sec. III: "the catalogue masses are themselves derived from a mass–radius relation without DM" |

In all runs the median star's pair kept under 1 percent of the planted change. The radius kept 99 to 105 percent of it. Radii 5 percent larger gave catalogue masses 0.033 to 0.040 solar masses too low.

As a control the mass was taken from the true value. The line set beforehand, 90 to 110 percent, was met in 21 of 24 runs; 3 gave 112 to 115, because the statistic subtracts medians of a skewed change. A second run with separate code fixed a star-by-star line (95 to 105 percent) first, used new seeds and three new changes, and passed all 126 runs.

Eclipsing binaries give masses without the relation. For the 9 white dwarfs of [Parsons et al. 2017](https://arxiv.org/abs/1706.05016) above 0.5 solar masses and below 40,000 K, radius divided by the standard radius averages 1.002 ± 0.018. Leaving out the one high star gives 0.996 ± 0.007. This bounds a change shared by these stars, of 0.51 to 0.84 solar masses. We did not convert it into the four papers' parameters.

## Discussion

The near zero follows from how the masses are made. The simulation illustrates it, shows that the change moves into the mass, and checks that no interpolation step brings it back.

The four papers use their own theory curves, and we did not rerun those fits. Against a different curve (zero temperature), about 15 percent or less of a planted change showed. A next step is to refit the limits with gravitational redshift or eclipsing binary masses, as [Lobato 2026](https://arxiv.org/abs/2612.06711) does for one dark matter model.

*AI assistance: catalogue queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Reproduce

```bash
python3 findings/code/white-dwarf-catalogue-masses-new-physics-limits/check.py
```
