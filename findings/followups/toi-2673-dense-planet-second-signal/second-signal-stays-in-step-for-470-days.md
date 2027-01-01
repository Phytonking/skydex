---
parent: toi-2673-dense-planet-second-signal
id: second-signal-stays-in-step-for-470-days
title: "The second signal of TOI-2673 stays in step for 470 days, as a planet should"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Own speeds from all 86 HARPS spectra confirm the 10.87-day signal. It stays in step, is equal in blue and red, and the star is too quiet to spin that fast. Warning sign: calcium shows a weak beat near 10.75 days in the first run."
reproduce:
  command: cd findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/chart.csv
      label: The numbers in the chart
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/own.py
      label: "Own speeds from the spectra"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/own.txt
      label: "Its output"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/own.csv
      label: "The speeds, also in three colours"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/ca.py
      label: "Calcium and H alpha"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/ca.csv
      label: "Its table"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/spd.py
      label: "Published speeds: periods"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/spd.txt
      label: "Its output"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/beat.py
      label: "Pieces in time"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/beat.txt
      label: "Its output"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/act.py
      label: "Own speeds, colours, activity"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/act.txt
      label: "Its output"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/ca2.py
      label: "Calcium beat and the one-day copy"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/ca2.txt
      label: "Its output"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/gp.py
      label: "Made-up spots"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/gp.txt
      label: "Its output"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/dips.py
      label: "Dips of the second planet"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/dips.txt
      label: "Its output"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/spin.py
      label: "Spin in TESS"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/spin.txt
      label: "Its output"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/quiet.py
      label: "Spin from calcium, plot data"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/quiet.txt
      label: "Its output"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/p_run1.csv
      label: "Plot: first run"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/p_run2.csv
      label: "Plot: second run"
    - path: findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/p_model.csv
      label: "Plot: model"
  data_inputs: "HARPS spectra (ESO Science Archive), speeds and line shapes of the entry, TESS-SPOC and QLP light curves and TESS cutouts (MAST)"
evidence:
  - label: "Second signal"
    value: "K 7.5 +- 0.5 m/s, period 10.876 (10.868 to 10.886) days"
  - label: "One-day copy at 1.098 days"
    value: "ruled out: 0 of 99 made-up sets"
  - label: "Blue, middle, red"
    value: "7.4 +- 0.6, 7.6 +- 0.6, 7.6 +- 0.9 m/s"
  - label: "Likely spin of the star"
    value: "33 to 42 days"
  - label: "Dips of the second planet"
    value: "none; deepest 59 ppm"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/toi-2673-dense-planet-second-signal/code/second-signal-stays-in-step-for-470-days/chart.csv", "x": "x", "y": ["s1", "s2"], "line": ["s3"]}
    mode: "scatter"
    x_label: "Place in the 10.876-day cycle"
    y_label: "Speed without the inner planet (m/s)"
    series:
      - label: "First run (Feb to June 2022)"
        style: points
        points:
          [[-0.433, -6.94], [-0.341, -6.876], [-0.247, 1.933], [-0.158, 4.131], [-0.07, 6.66], [-0.004, 8.623], [0.082, 4.946], [0.191, 2.613],
           [0.344, -4.615], [0.455, -5.073]]
      - label: "Second run (Nov 2022 to May 2023)"
        style: points
        points:
          [[-0.445, -6.841], [-0.33, -3.597], [-0.234, 0.655], [-0.069, 6.209], [0.122, 5.919], [0.289, -1.745], [0.408, -6.164]]
      - label: "One steady wave"
        style: line
        points:
          [[-0.5, -7.557], [-0.475, -7.464], [-0.45, -7.187], [-0.425, -6.733], [-0.4, -6.114], [-0.375, -5.343], [-0.35, -4.442], [-0.325, -3.431],
           [-0.3, -2.335], [-0.275, -1.182], [-0.225, 1.182], [-0.2, 2.335], [-0.175, 3.431], [-0.15, 4.442], [-0.125, 5.343], [-0.1, 6.114],
           [-0.075, 6.733], [-0.05, 7.187], [-0.025, 7.464], [0, 7.557], [0.025, 7.464], [0.05, 7.187], [0.075, 6.733], [0.1, 6.114],
           [0.125, 5.343], [0.15, 4.442], [0.175, 3.431], [0.2, 2.335], [0.225, 1.182], [0.275, -1.182], [0.3, -2.335], [0.325, -3.431],
           [0.35, -4.442], [0.375, -5.343], [0.4, -6.114], [0.425, -6.733], [0.45, -7.187], [0.475, -7.464], [0.5, -7.557]]
---

## Findings

**The second signal of TOI-2673, at 10.87 days, holds up, and a planet explains it best. It keeps its size and its beat for 470 days, it is equally strong in blue and red light, and the star is too quiet to spin that fast. We also found one warning sign: in the first five months, the star's calcium light shows a weak beat at nearly the same period.**

We measured our own speeds from all 86 public HARPS spectra. They agree with the entry's speeds within 1.2 m/s.

| | Our speeds | The entry |
|---|---|---|
| Swing of the inner planet, K | 7.2 to 7.3 m/s | 7.6 ± 0.6 |
| Swing of the second signal, K | 7.5 ± 0.5 m/s | 7.1 ± 0.6 |
| Period of the second signal | 10.876 (10.868 to 10.886) days | 10.863 ± 0.013 |

The entry left three questions open. We tested each.

### 1. Is it really 10.87 days, or 1.098?

Spectra taken once per night can mix up these two periods. In our speeds, 10.87 days fits better by 5.9 in log-likelihood. We made 99 sets of speeds for each case. If 1.098 days were true, 10.87 days never won by that much. If 10.87 days is true, it does so in 96 of 99 sets. So the longer period is right.

### 2. Does it come from the star itself?

**Steady beat.** We cut the published speeds into four pieces in time and fitted each one alone.

| Piece | Swing (m/s) | Phase |
|---|---|---|
| First run, part 1 | 6.3 ± 1.1 | 197° ± 10° |
| First run, part 2 | 9.2 ± 1.1 | 188° ± 7° |
| First run, part 3 | 7.0 ± 1.2 | 173° ± 9° |
| Second run, 5 to 11 months later | 7.5 ± 1.1 | 202° ± 8° |

Spots come and go, so their beat usually wanders. We made 1,000 sets of speeds with spots on a spinning star. For spots that last up to 160 days, 2 of 800 sets look as strong and steady as the real signal. For spots that last 400 days, it is 9 of 200. With a planet it is 79 of 100.

**No colour.** Spots usually pull harder on blue light. Here the swing is 7.4 ± 0.6 m/s in blue, 7.6 ± 0.6 in the middle and 7.6 ± 0.9 in red. This also speaks against light from the faint companion star 1.06″ away.

**A quiet star.** The average calcium light of the star is low (log R′HK about −5.06). Such stars usually spin once in 33 to 42 days, not in 11.

**Activity does not replace it.** When we add calcium, H alpha, line shape and line width to the fit, the signal gets stronger, not weaker (gain 60 instead of 48).

### 3. Does this planet cross the star?

No. We searched seven TESS sectors at every possible time. The deepest dip is 59 parts per million, which is noise. We would have found dips of 200 in all 40 tests. A planet of 24 Earth masses should make a deeper dip, so it does not cross the star. The same search finds the inner planet at 33 sigma.

## The warning sign

- The calcium light has a weak wave at 10.75 days. None of 900 shuffled sets has one as strong so close to the signal.
- It is there in the first run (3.8 sigma) but not clearly in the second (1.6 sigma), where it is also out of step by about 130°. The speed stays in step.
- So a part of the speed signal in the first run could come from the star. The second run alone still gives 8.1 ± 0.9 m/s.
- H alpha follows what is left of the speeds after both planets (r = −0.40). So the star does add some noise of its own.

We think that a planet is the best explanation, but this is not yet a proof.

## Tests that did not settle anything

- **Spin from TESS.** The best slow wave is different in each sector (from 3 to 28 days), so TESS does not show the spin.
- **Line shape and width.** Their strongest beats are at 20 and 57 days, not at 10.87. They could fit a spin near 40 days, but they are weak.

## Limits

- All the speeds come from the same 86 spectra as the entry's. Our method is different, but the data are not.
- The spin estimate comes from an average rule for stars, and our calcium scale is not checked with standard stars.
- Our spot simulations use one simple kind of spot pattern.
- We did not test which of the two stars has the 1.91-day dips.
- We chose the calcium tests by run after we had seen the calcium beat.

## Next steps

- A third season of speeds would decide: a planet must stay in step.
- Calcium should be measured in the same spectra, to see if its beat comes back.
