---
parent: tess-toi-2824-3062-eclipse-sources
id: neighbours-explain-all-the-lost-light
title: "TOI-2824.01 and TOI-3062.01: the neighbouring stars explain all of the lost light"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Gaia sees the stars separately. The eclipses of the two neighbours must cost TESS 0.56% and 1.00% of the light. Our own fit to the TESS images finds 0.52% and 1.00%, so almost nothing is left for a planet."
reproduce:
  command: cd findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/tap.py
      label: "Asks the Gaia archive"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/run.sh
      label: "Runs every test"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/clock.py
      label: "Sun correction"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/gaia.py
      label: "Each star alone in Gaia"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/gaia.txt
      label: "Its output"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/tess.py
      label: "Counts and splits the lost light in TESS"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/tess.txt
      label: "Its output"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/checks.py
      label: "Blind search, other phases, flicker"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/checks.txt
      label: "Its output"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/plant.py
      label: "Planted dips"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/plant.txt
      label: "Its output"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/s8.py
      label: "Sector 8"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/s8.txt
      label: "Its output"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/final.py
      label: "Room for the target, coming eclipses"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/final.txt
      label: "Its output"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/p_a.csv
      label: "Plot: TOI-2824"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/p_aline.csv
      label: "Plot: expected for TOI-2824"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/p_b.csv
      label: "Plot: TOI-3062"
    - path: findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/p_bline.csv
      label: "Plot: expected for TOI-3062"
  data_inputs: "TESS full-frame cutouts of 17 sectors (MAST), Gaia DR4 epoch photometry of 11 stars (ESA)"
evidence:
  - label: "TOI-2824: lost light expected and seen"
    value: "0.56 +- 0.03% and 0.52 +- 0.03%"
  - label: "TOI-3062: lost light expected and seen"
    value: "1.00 +- 0.06% and 1.00 +- 0.03%"
  - label: "Room for a dip of the target (95%)"
    value: "below 0.06% and below 0.13%"
  - label: "Blind search in Gaia alone"
    value: "2.2154 and 4.865 days, on the neighbours"
  - label: "Second eclipse next to TOI-2824"
    value: "1.5 +- 0.2% in Gaia, weaker in TESS"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tess-toi-2824-3062-eclipse-sources/code/neighbours-explain-all-the-lost-light/chart.csv", "x": "x", "y": ["s1", "s3"], "line": ["s2", "s4"]}
    mode: "scatter"
    x_label: "TESS sector"
    y_label: "Lost light (% of the light of the target)"
    series:
      - label: "TOI-2824, seen"
        style: points
        points:
          [[7, 0.408], [34, 0.558], [61, 0.588], [88, 0.542], [108, 0.602], [109, 0.588], [110, 0.452], [111, 0.418]]
      - label: "TOI-3062, seen"
        style: points
        points:
          [[9, 0.954], [10, 0.905], [36, 1.045], [37, 0.981], [63, 1.032], [64, 0.936], [90, 0.947], [99, 1.052],
           [111, 1.054]]
      - label: "TOI-2824, expected from the neighbour"
        style: line
        points:
          [[5, 0.558], [113, 0.558]]
      - label: "TOI-3062, expected from the neighbour"
        style: line
        points:
          [[5, 1.002], [113, 1.002]]
---

## Findings

**The entry is right about both planet candidates. The dips come from the faint stars next to them. We went one step further and counted the lost light. The eclipse of the neighbour explains all of it, so nothing is left over for a planet with the same clock.**

The entry left this open: even if the neighbour makes most of the dip, the target could still have a smaller dip of its own. We tested it in two independent steps.

1. Gaia sees each star separately. It tells us how deep the neighbour's eclipse is, and how bright the neighbour is. This gives the light that TESS must lose.
2. TESS sees all stars in one blur. We measured how much light it really loses, with our own fit to the raw images.

| | TOI-2824.01 | TOI-3062.01 |
|---|---|---|
| Neighbour | TIC 128135101, 5.5″ west | TIC 463343277, 6.1″ northeast |
| Neighbour fades in Gaia by | 9.3 ± 0.2% | 17.9 ± 0.7% |
| Target fades in Gaia by | −0.4 ± 0.4% | 0.0 ± 0.2% |
| Neighbour's light against the target's | 6.0% | 5.6% |
| **Lost light expected from the neighbour** | **0.56 ± 0.03%** | **1.00 ± 0.06%** |
| **Lost light seen by TESS** | **0.52 ± 0.03%** | **1.00 ± 0.03%** |
| Room for a dip of the target itself | below 0.06% | below 0.13% |
| Depth listed for the planet candidate | 0.47% | 1.08% |

All percentages of lost light are parts of the target's light. The limits are 95% limits.

### Found with Gaia alone

We also searched the Gaia visits of each star for a repeating dip, without any help from TESS. We tried about 67,700 periods from 1.05 to 12 days.

- The western star near TOI-2824 gives 2.2154 days. Only twice this period comes close.
- The northeastern star near TOI-3062 gives 4.865 days. This one is a narrow win: other periods reach 21.7, and the best has 23.0.

### New: a second, shallow eclipse

The western star near TOI-2824 also fades by 1.5 ± 0.2% half an orbit later (6.5 sigma, 8 visits). Of all other phases we tried, this is the strongest. So two different stars eclipse each other, and the period is really 2.2155 days, not twice as long.

## Controls

- **Other stars.** Four more stars near TOI-2824 and three more near TOI-3062 do not fade at the clock of the dips. The largest change is 2 sigma.
- **Planted dips.** We put the same lost light on the target or on the neighbour, at four wrong clocks, in the real images. The fit puts it back on the right star: at most 0.12% (TOI-2824) and 0.20% (TOI-3062) lands on the wrong one. The total comes back within 11%.
- **Splitting the lost light in the images.** If TESS may choose freely, the neighbour near TOI-2824 takes 0.43 ± 0.05% and the target 0.08 ± 0.05%. Near TOI-3062 it is 1.14 ± 0.17% and −0.11 ± 0.19%.
- **Sector by sector.** The neighbour fits better than the target in 7 of 8 sectors (TOI-2824) and in 7 of 9 (TOI-3062). The entry has 8 of 8 and 8 of 9.

## Tests that did not settle anything

- **Three sectors.** In sector 111 for TOI-2824, and in sectors 10 and 99 for TOI-3062, our fit favours the target. The entry found this for sector 99 too. For TOI-3062 the split jumps between sectors by more than its errors. The two stars are only a quarter of a pixel apart, so a tiny error in position is enough. The total lost light does not have this problem: for TOI-3062 it agrees in all nine sectors. For TOI-2824 it scatters a little more than its errors (chi-square 13 for 7), and we widened the error for that.
- **Sector 8** covers TOI-2824 and is not in the entry. We hoped for a fresh test, but the star falls off the edge of the chip.
- **The second eclipse in TESS.** We expect 0.09% and see 0.03 ± 0.02%. That is lower than it should be by almost 3 sigma. The second eclipse needs better data.
- **Odd Gaia visits of the TOI-3062 target.** Some visits of this star are too faint for no clear reason. So its blind search shows a signal of 16 at many periods, and one other phase (0.28) gives a false dip of 1.7% at 8 sigma. At the clock of the real dips it shows nothing, but only 3 visits test that.
- **Gaia's blue and red light** of the western star is spoiled by the bright target, so we could not compare colours.

## Limits

- We assume that the eclipse is as deep in TESS's red light as in Gaia's broad band. The entry's ZTF data (11.1 ± 1.8% in green and red light) agree with this.
- The light ratio comes from Gaia's brightness and colour. We allowed 5% for its error; this is our own choice. Gaia's red band gives 6.1% for both, and then there is even less room for the target.
- Only 6 and 3 Gaia visits fall fully inside the eclipses.
- The periods and the clock for the main test are the entry's.
- The limits hold for a planet with the same clock. A planet with another period is not excluded.
- The target of TOI-2824 flickers by about 1% in Gaia, with a possible 4.1-day wave. That makes Gaia's direct check of this star weak.
- The link between TOI-3062 and its neighbour was known before the entry (Santa Cruz Carrión 2026). The entry says so.

## Next steps

- Both candidates look like false alarms. Only the TESS team can change their official status.
- One image series from a telescope that separates stars 5″ apart would show it directly. The next middles of the eclipses (UTC, as seen from Earth, from the entry's clock) are 4 January 2027 at 19:15, 7 January at 00:26 and 9 January at 05:36 for TOI-2824, and 5 January at 21:42, 10 January at 18:27 and 15 January at 15:12 for TOI-3062.
