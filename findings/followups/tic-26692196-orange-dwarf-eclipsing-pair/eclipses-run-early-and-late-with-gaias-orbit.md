---
parent: tic-26692196-orange-dwarf-eclipsing-pair
id: eclipses-run-early-and-late-with-gaias-orbit
title: "TIC 26692196: the third star is confirmed, the eclipses run early and late with Gaia's orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The third star is confirmed. Gaia's 1,053-day orbit foretells when the eclipses run early and late, by up to 7 minutes, in ZTF and TESS. Without Gaia the eclipses give 1,071 days. The star has about 0.7 suns and probably gives a good part of the light."
reproduce:
  command: cd findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/orbit.csv
      label: "Orbit listed in Gaia DR4"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/sunclock.py
      label: "Barycentric clock"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/data.py
      label: "Brightness from ZTF and TESS"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/data.txt
      label: "Output"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/ap.py
      label: "Reads Gaia passes"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/outer.py
      label: "Orbit tools"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/delay.py
      label: "Gaia orbit against the eclipses, size free"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/delay.txt
      label: "Output"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/steps.py
      label: "Delays with no orbit assumed"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/steps.txt
      label: "Output"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/rival.py
      label: "Rival orbits and period search"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/rival.txt
      label: "Output"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/joint.py
      label: "One orbit for positions and eclipses"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/joint.txt
      label: "Output"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/extra.py
      label: "ZTF alone, second eclipse, forecasts, chart"
    - path: findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/extra.txt
      label: "Output"
  data_inputs: "ZTF g, r and i light curves (IRSA); TESS full-frame cutouts, sectors 56 and 83 (MAST); Gaia DR4 two-body orbit table and single-pass positions (ESA)"
evidence:
  - label: "Gain of Gaia's orbit in the eclipse times"
    value: "146; with ZTF alone 40"
  - label: "Random orbits that fit as well"
    value: "0 of 1,800, with and without TESS"
  - label: "Outer period from the eclipses alone"
    value: "1,071 days; Gaia lists 1,053 +- 31"
  - label: "Path of the pair and path of the light"
    value: "1.0 au (0.8 to 1.5) and 0.53 au (0.47 to 0.58)"
  - label: "Third star for a pair of 1 sun"
    value: "0.7 suns (0.5 to 1.25)"
  - label: "Its share of the light"
    value: "about 22% (13 to 35%), or else 64% (54 to 76%)"
  - label: "Second eclipse in red, before and after July 2021"
    value: "5.9 +- 0.7% and 4.5 +- 0.8%, no clear change"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-26692196-orange-dwarf-eclipsing-pair/code/eclipses-run-early-and-late-with-gaias-orbit/chart.csv", "x": "x", "y": ["s2", "s3"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Minutes late"
    series:
      - label: "ZTF"
        style: points
        points:
          [[2020.772, 3], [2021.785, 0.7], [2022.388, -7.3], [2022.785, -5.3], [2023.401, 7.2], [2023.811, 4.6], [2024.373, 4.1], [2024.852, -2.8]]
      - label: "TESS"
        style: points
        points:
          [[2022.714, -6.8], [2024.72, -0.3]]
      - label: "Orbit from Gaia and eclipses together"
        style: line
        points:
          [[2019.595, -8.498], [2019.658, -8.711], [2019.69, -8.788], [2019.722, -8.839], [2019.753, -8.855], [2019.785, -8.827], [2019.817, -8.739], [2019.848, -8.566],
           [2019.88, -8.265], [2019.912, -7.755], [2019.943, -6.871], [2019.975, -5.349], [2020.007, -3.443], [2020.038, -1.931], [2020.07, -0.852], [2020.101, -0.051],
           [2020.133, 0.569], [2020.165, 1.063], [2020.196, 1.464], [2020.228, 1.793], [2020.26, 2.064], [2020.291, 2.288], [2020.323, 2.472], [2020.355, 2.623],
           [2020.386, 2.745], [2020.418, 2.841], [2020.45, 2.915], [2020.481, 2.968], [2020.513, 3.003], [2020.544, 3.023], [2020.576, 3.027], [2020.639, 2.995],
           [2020.703, 2.917], [2020.766, 2.8], [2020.798, 2.727], [2020.861, 2.559], [2020.893, 2.464], [2020.956, 2.254], [2021.051, 1.894], [2021.146, 1.487],
           [2021.241, 1.041], [2021.336, 0.56], [2021.494, -0.303], [2021.589, -0.852], [2021.684, -1.418], [2021.779, -1.997], [2022.063, -3.768], [2022.158, -4.347],
           [2022.253, -4.905], [2022.316, -5.259], [2022.348, -5.427], [2022.411, -5.744], [2022.443, -5.889], [2022.506, -6.144], [2022.538, -6.249], [2022.57, -6.334],
           [2022.601, -6.395], [2022.633, -6.425], [2022.665, -6.415], [2022.696, -6.351], [2022.728, -6.213], [2022.759, -5.966], [2022.791, -5.546], [2022.823, -4.826],
           [2022.854, -3.563], [2022.886, -1.695], [2022.918, 0.002], [2022.949, 1.22], [2022.981, 2.109], [2023.013, 2.788], [2023.044, 3.323], [2023.076, 3.755],
           [2023.108, 4.108], [2023.139, 4.399], [2023.171, 4.639], [2023.202, 4.838], [2023.234, 5], [2023.266, 5.132], [2023.297, 5.237], [2023.329, 5.319],
           [2023.361, 5.379], [2023.392, 5.421], [2023.424, 5.446], [2023.456, 5.456], [2023.519, 5.434], [2023.551, 5.404], [2023.582, 5.364], [2023.646, 5.253],
           [2023.709, 5.106], [2023.804, 4.829], [2023.867, 4.611], [2023.93, 4.369], [2023.994, 4.106], [2024.089, 3.677], [2024.152, 3.371], [2024.247, 2.884],
           [2024.342, 2.368], [2024.437, 1.829], [2024.595, 0.89], [2024.69, 0.308], [2024.911, -1.071], [2025.069, -2.038], [2025.164, -2.59], [2025.259, -3.102],
           [2025.291, -3.259], [2025.354, -3.546], [2025.418, -3.784], [2025.449, -3.876], [2025.481, -3.947], [2025.512, -3.989], [2025.544, -3.995], [2025.576, -3.953],
           [2025.607, -3.845], [2025.639, -3.644], [2025.671, -3.297], [2025.702, -2.709], [2025.734, -1.68], [2025.766, 0.018], [2025.797, 1.868], [2025.829, 3.249],
           [2025.861, 4.241], [2025.892, 4.987]]
---

## Findings

**The third star is confirmed. Gaia's 1,053-day orbit foretells when the eclipses run early and late, and they do. The finding tried this too, but another period did just as well, so it left the question open. The third star is also heavier than the finding's limit, and it probably gives a good part of the light.**

**1. Delays measured without any orbit.** We fitted one time shift to each stretch of data (chart). Against the clock of the finding the main eclipses move from about 7 minutes early to 7 minutes late.

| Stretch | Source | Main eclipses |
|---|---|---|
| July to December 2020 | ZTF | 3.0 ± 1.3 min late |
| May to September 2021 | ZTF | 0.7 ± 2.8 min late |
| March to August 2022 | ZTF | 7.3 ± 1.8 min early |
| September 2022 | TESS 56 | 6.8 ± 0.3 min early |
| August to December 2022 | ZTF | 5.3 ± 1.3 min early |
| February to August 2023 | ZTF | 7.2 ± 2.3 min late |
| August to December 2023 | ZTF | 4.6 ± 1.3 min late |
| February to August 2024 | ZTF | 4.1 ± 2.3 min late |
| September 2024 | TESS 83 | 0.3 ± 0.8 min early |
| August 2024 to January 2025 | ZTF | 2.8 ± 2.3 min early |

Four more stretches have only 4 or 5 readings inside the eclipse and errors of 8 to 17 minutes. We left them out of the table and the chart, but not out of the fits. One of them (winter and spring 2021) is off by 28 ± 9 minutes, about three times its error. We have no explanation for it.

**2. They follow Gaia's orbit.** We took period, ovalness, direction and closest approach from the Gaia table. Only the size of the swing, the zero and the rate of the clock were free. The fit improves by 146.

| Test | Gain of Gaia's orbit | Random orbits that do as well |
|---|---|---|
| All data | 146 | 0 of 1,800 |
| TESS counted at a quarter | 86 | 0 of 1,800 |
| ZTF alone | 40 | 0 of 1,800 |

The best random orbits come close (144 for all data). Almost all of these have nearly the same period as Gaia's, or about half of it.

**3. The eclipses find the period by themselves.** We searched outer periods from 120 to 3,000 days without any help from Gaia. The best is 1,071 days. Gaia lists 1,053 ± 31.

**4. The third star is heavy and bright.** The eclipse delays show the true path of the pair. Gaia shows the path of the light of all three stars. The two are not equal:

| From both together | |
|---|---|
| Outer period | 1,057 days (1,048 to 1,074) |
| Ovalness | 0.81 (0.62 to 0.90) |
| Path of the pair, half axis | 1.0 au (0.8 to 1.5) |
| Path of the light, half axis | 0.53 au (0.47 to 0.58) |
| Third star, if the pair weighs 1 sun | 0.7 suns (0.5 to 1.25) |

A third star that gives light pulls the centre of light back towards itself. That explains the smaller path of the light. It would give about 22% of the light (13 to 35%), or else 64% (54 to 76%). The finding set a lower limit of 0.3 suns for a third star with little light. It also saw that the system is about one magnitude too bright. Light from the third star explains part of that. **The true eclipses are then deeper than the 24% we see.**

## Smaller points

- **Mean period.** With the swing taken out it is 1.956857 days, against 1.956854 in the finding.
- **The second eclipse.** The finding saw it change from 4.6 to 2.6% and did not know why. With the delays included we get 5.9 ± 0.7% and 4.5 ± 0.8% in red light before and after July 2021. This is no clear change. In green light it is 3.1 ± 1.0 and 2.5 ± 0.9%.
- **Colours.** The second eclipse grows from about 3% in green to 5% in red and 8% in near infrared. This fits a cooler companion, as the finding says.

## Controls

- **Wrong place in the orbit.** We kept Gaia's orbit but moved the closest approach. The gain is 146 at Gaia's date. It stays above 125 up to 0.16 of a period later, and falls to 2 when moved 0.08 earlier or to 1 when moved 0.36 later. But it climbs back to 116 at 0.60 later. So this test supports Gaia's date without proving it alone.
- **Linked noise.** TESS readings follow each other closely, so their noise is linked. That is why we repeated all tests with TESS at a quarter of its weight and without it.

## Limits

- An outer period near 564 days fits the eclipses almost as well (circle: gain 131 against 137). Gaia's orbit decides between them.
- The size of the swing depends strongly on the ovalness, which is poorly known. This causes most of the error of the third star's mass.
- The errors come from 63 redrawn sets. In a third of them the ovalness ran to the edge of our search at 0.90.
- Nobody has weighed the pair. For 0.8 or 1.2 suns the third star has 0.63 or 0.79.
- TESS mixes in light of neighbours, so its depths mean nothing here. Its times are not affected.
- We did not test the TESS clock with neighbour stars for these two sectors in this report.
- One web search found no earlier report on this star.

## Next steps

- **Watch the next closest approach**, around August 2028. The eclipses should then come later by about 10 minutes within months.
- A spectrum in the near infrared could show the lines of the third star directly.
