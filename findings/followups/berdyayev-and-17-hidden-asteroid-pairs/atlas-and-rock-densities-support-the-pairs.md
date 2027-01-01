---
parent: berdyayev-and-17-hidden-asteroid-pairs
id: atlas-and-rock-densities-support-the-pairs
title: "ATLAS readings and sensible rock densities support most of the 16 hidden pairs"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "ATLAS readings alone give 14 of the 16 orbits and four of the fast spins. Two separate bodies fit the TESS dips better than a touching pair for all 16, clearly so for 14. The dips also give normal asteroid densities, 513 to 3449 kg per cubic metre."
reproduce:
  command: cd findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/chart.csv
      label: The numbers in the chart
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/mpc.py
      label: "Readings and distances"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/run.sh
      label: "Runs every test"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/atlas.py
      label: "Blind orbit search, ATLAS"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/atlas.txt
      label: "Output"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/spin.py
      label: "Blind spin search, ATLAS"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/spin.txt
      label: "Output"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/pair.py
      label: "Model of two round bodies with shadows"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/pair.txt
      label: "Output, candidates"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/ctl.csv
      label: "The 18 ordinary asteroids"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/ctl.txt
      label: "Output, ordinary asteroids"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/plant.py
      label: "Planted curves and chance"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/plant.txt
      label: "Output"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/table.py
      label: "Tables"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/fits.csv
      label: "All fits"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/c_cand.csv
      label: "Plot: candidates"
    - path: findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/c_ctl.csv
      label: "Plot: ordinary asteroids"
  data_inputs: "ATLAS readings at the Minor Planet Center; JPL Horizons; TESS light curves of Pal et al. 2020"
evidence:
  - label: "Orbits found blind in ATLAS"
    value: "14 of 16 (not 41753 and 27543)"
  - label: "Fast spins found blind in ATLAS"
    value: "4 of 7"
  - label: "Separate bodies against a touching pair"
    value: "better by 25 to 371 for the 16; at most 29 for 18 ordinary slow asteroids"
  - label: "Densities from the dips"
    value: "513 to 3449 kg/m3, middle value 1763"
  - label: "Berdyayev"
    value: "dips in all 8 ATLAS seasons, 2017 to 2026; about 2200 kg/m3"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/berdyayev-and-17-hidden-asteroid-pairs/code/atlas-and-rock-densities-support-the-pairs/chart.csv", "x": "x", "y": ["s1", "s2"]}
    mode: "scatter"
    x_label: "How much worse a touching pair fits (chi-squared)"
    y_label: "Density from the dips (kg per cubic metre)"
    series:
      - label: "16 candidates"
        style: points
        points:
          [[233.2, 2187], [50.5, 3126], [106, 1717], [25.1, 1980], [119, 1809], [87.9, 1243], [370.6, 942], [135.8, 1521],
           [72.5, 1319], [85.4, 1836], [50.6, 3449], [120.8, 1930], [60.5, 513], [54.8, 1057], [308.2, 865], [29.1, 3331]]
      - label: "18 ordinary slow asteroids"
        style: points
        points:
          [[3.8, 196], [-0.2, 194], [28.9, 199], [0, 23], [4.4, 451], [2.1, 1458], [1.1, 3704], [4.9, 69],
           [8.8, 1051], [0.1, 29], [8.2, 293], [13.8, 1207], [17.4, 2603], [1.3, 644], [-0.2, 36], [22.1, 85],
           [0.3, 239], [4.2, 340]]
---

## Findings

**The pairs hold up. We made three tests that the entry does not report. Brightness readings of the ATLAS telescopes alone give 14 of the 16 orbits. A model with two separate bodies fits the dips better than one touching pair in all 16 cases, and clearly so in 14. And the dips give the density of normal asteroids, which nothing in the model forces.**

| Asteroid | ATLAS finds the orbit | ATLAS finds the spin | Touching pair fits worse by | Density (kg/m³), with range |
|---|---|---|---|---|
| (4184) Berdyayev | yes | – | 233 | 2187 (2187 to 2791) |
| (16659) 1993 UH1 | yes | – | 51 | 3126 (1874 to 4927) |
| (47399) 1999 XK116 | yes | – | 106 | 1717 (894 to 2201) |
| (115170) 2003 SF81 | yes | – | 25 | 1980 (526 to 7412) |
| (16675) Torii | yes | yes, 4.734 h | 119 | 1809 (1719 to 4390) |
| (15027) 1998 UF8 | yes, weakly | yes, 5.447 h | 88 | 1243 (830 to 2960) |
| (35120) 1992 EN7 | yes | no | 371 | 942 (815 to 1153) |
| (16627) 1993 JK | yes, after the spin | yes, 2.396 h | 136 | 1521 (1420 to 2003) |
| (20967) 1978 VF6 | yes | no | 73 | 1319 (1102 to 2562) |
| (12120) Rebeccagrella | yes | – | 85 | 1836 (1568 to 2332) |
| (31472) 1999 CT36 | yes | yes, 3.32 h | 51 | 3449 (2624 to 6643) |
| (81152) 2000 EY148 | **yes, new** | – | 121 | 1930 (1502 to 2474) |
| (41753) 2000 VH30 | no | no | 61 | 513 (375 to 637) |
| (98530) 2000 VR34 | **yes, new** | – | 55 | 1057 (965 to 1148) |
| (27543) 2000 JC13 | no | – | 308 | 865 (447 to 1034) |
| (43540) 2001 EY13 | yes | – | 29 | 3331 (976 to 4804) |

"Worse by" is the rise in chi-squared, scaled to the noise. The density assumes two round bodies of the same material.

### What is new for single objects

- **(81152) and (98530)** get stronger. ZTF alone did not settle their orbits in the entry. In ATLAS, half the orbit is the strongest rhythm for both.
- **(115170) and (43540)** have real orbits, but the shape of their dips proves less. Ordinary asteroids reach the same score (see below). The entry ranks (115170) among its seven strongest.
- **(41753)** is the weakest. ATLAS shows neither its orbit nor its spin, and its density is low. Its dips are shallow, so ATLAS may simply miss them.
- **(27543)** has sharp dips in 2018, but ATLAS does not confirm the orbit. This fits with the entry, which saw no dips after 2018.

### Berdyayev

The ATLAS readings show both dips in all eight seasons from 2017 to 2026. The two bodies have a size ratio of about 0.87. Their distance is 4.6 times the radius of the larger one. The TESS data of 2023 give a density of about 1550, the data of 2018 about 2190.

### Why the density matters

For a given orbit, short dips mean bodies that are small for their distance, and so dense. Longer dips mean a low density. A slow single rock has no reason to give a sensible value. The 16 candidates give 513 to 3449, with a middle value of 1763. Real asteroids lie mostly between 1000 and 3500.

We also drew dips of random width, within the limits of the entry's search. They give a density between 500 and 3500 in 41% of cases. So one good value means little, but 16 out of 16 would happen by chance less than once in a million.

## Controls

- **Ordinary slow asteroids.** We ran 18 others from the same TESS catalogue through the same fit. They have periods of 13 to 40 hours and large brightness changes. The touching pair is worse by at most 29. For 12 of the 18 the density is below 500, far too low for a pair. This is the chart.
- **Planted pairs.** 18 made-up pairs of 2000 kg/m³ came back with a middle value of 1780, from 784 to 2379. The touching pair was worse by 97 or more every time.
- **Planted touching rocks.** 18 made-up ones never scored above 9.
- **Takoyaki.** The entry's earlier pair gives 479 and 1368 kg/m³. ATLAS finds its orbit too.

## Tests that did not settle anything

- **Finding the orbit in ATLAS does not prove a pair.** Any slow rock would show its rhythm there. It proves that the period is right and lasts for years. The evidence for two bodies is the shape of the dips and the second spin.
- **Three fast spins** (1992 EN7, 1978 VF6 and 2000 VH30) do not show up in ATLAS. They may be too weak for it.

## Limits

- The bodies in the model are round, with simple egg-shape waves added. Real bodies are not round, so each density can be wrong by a third or more.
- A "touching pair" stands for a single rock. An odd single shape could mimic short dips better than our model does.
- Our first version of the fit got stuck and missed the dips of eight asteroids. We replaced it with a full search of all shapes before we ran the final comparison.
- The fit with separate bodies has one more free number than the touching one.
- The entry lists Minor Planet Center readings as a source, and ATLAS is part of them. A few of its ground checks may use the same readings.
- We did not test the entry's share of 3.2% or its seven "possible" cases.

## Next steps

- Watch the dips of (115170) and (43540) with a larger telescope. Flat light between short dips would settle them.
- Look again at (41753) with a telescope that reaches 1%.
- Berdyayev in October 2027 remains the best target, as the entry says.
