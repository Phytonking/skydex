---
parent: dk-pyxidis-eclipses-traded-depths
id: both-stars-seen-and-not-equal
title: "DK Pyxidis: both stars seen in Gaia spectra, the oval orbit confirmed, and the stars are not equal"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Gaia spectra show both stars and confirm the oval orbit without eclipses. The stars are not equal, as the finding assumed: the one hidden in the deeper eclipse today gives about 2.3 times the light of the other. The turn of the orbit and the dates hardly change."
reproduce:
  command: cd findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/chart.csv
      label: The numbers in the chart
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/run.sh
      label: "Runs every test"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/tap.py
      label: "Gaia archive query"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/btpl.py
      label: "B-star templates"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/btpl.txt
      label: "Output"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/dk.py
      label: "Two stars with free spectra on one oval orbit"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/dk.txt
      label: "Output"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/grid.py
      label: "Map over both swings"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/grid.txt
      label: "Output"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/temp.py
      label: "Both stars from real templates"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/temp.txt
      label: "Output"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/split.py
      label: "Line strengths on both sides of the orbit"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/split.txt
      label: "Output"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/check.py
      label: "Planted stars and redrawn dates"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/plant.txt
      label: "Output"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/boot.txt
      label: "Output"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/sizes.py
      label: "TESS eclipses with unequal stars"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/sizes.txt
      label: "Output"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/tides.py
      label: "Errors, past and future, tides"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/tides.txt
      label: "Output"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/lines.py
      label: "Chart data and spreads"
    - path: findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/lines.txt
      label: "Output"
  data_inputs: "Gaia DR4 single spectra of DK Pyxidis and of six template stars (ESA); TESS brightness around the eclipses from the table of the finding"
evidence:
  - label: "Oval shape from spectra alone"
    value: "0.32 to 0.35 (+- 0.04); finding 0.325"
  - label: "Long axis in mid-2017"
    value: "180 to 190 degrees (+- 8); finding 183"
  - label: "Light, star B over star A"
    value: "about 2.3 (36 redraws: 1.6 to 3.2); finding assumed equal stars"
  - label: "Sizes, share of the distance"
    value: "0.116 and 0.179; finding 0.150 each"
  - label: "Turn of the axis with unequal stars"
    value: "0.76 +- 0.05 degrees a year; finding 0.72 +- 0.04"
  - label: "Masses"
    value: "about 6.5 and 7.5 suns, good to a quarter at best"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/dk-pyxidis-eclipses-traded-depths/code/both-stars-seen-and-not-equal/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Light of star B compared with star A"
    y_label: "Misfit of the TESS eclipses above the best"
    series:
      - label: "Gaia spectra, 36 redraws (height has no meaning)"
        style: points
        points:
          [[1.63, 0], [1.77, 0], [1.82, 0], [1.82, 0], [1.88, 0], [1.88, 0], [1.94, 0], [2.03, 0],
           [2.04, 0], [2.07, 0], [2.09, 0], [2.11, 0], [2.14, 0], [2.16, 0], [2.19, 0], [2.19, 0],
           [2.24, 0], [2.25, 0], [2.26, 0], [2.29, 0], [2.31, 0], [2.4, 0], [2.42, 0], [2.46, 0],
           [2.47, 0], [2.48, 0], [2.48, 0], [2.49, 0], [2.51, 0], [2.51, 0], [2.54, 0], [2.67, 0],
           [2.71, 0], [2.96, 0], [3.16, 0], [3.2, 0]]
      - label: "TESS eclipses: two equal minima"
        style: line
        points:
          [[0.25, 42], [0.37, 4.6], [0.55, 0], [0.7, 3.4], [0.94, 6.5], [1.18, 6.6], [1.5, 4.2], [1.98, 0.8],
           [2.31, 0.3], [2.72, 2.7], [3.25, 11.4], [3.94, 32.5]]
---

## Findings

**Gaia's spectra show both stars of DK Pyxidis moving. They confirm the finding's oval orbit without using any eclipse. They also show that the two stars are not alike: one gives about twice as much light as the other.** The finding assumed two equal stars and guessed their masses, because no speeds were known. Gaia DR4 has 62 spectra from 2014 to 2020. It lists no speed for the star in its main table, so we measured the motion ourselves.

| | Finding (eclipses only) | Gaia spectra, no eclipse depths used |
|---|---|---|
| Ovalness of the orbit | 0.325 | 0.32 to 0.35 (± 0.04) |
| Direction of the long axis, mid-2017 | 183 degrees | 180 to 190 (± 8) |
| Light of star B compared with star A | equal (assumed) | **about 2.3 times (1.9 to 2.6)** |
| Masses | 7.5 suns each (guess) | about 6.5 (A) and 7.5 (B), each good to a quarter at best |

Star A is the one hidden in the finding's "second" eclipse. Star B is hidden in the "first" one, the deeper eclipse today. When nothing may move, the fit to the spectra is worse by about 2,900 in chi-squared.

## Which star is the larger one

**The eclipses alone cannot tell.** We fitted the finding's TESS eclipses again with stars of unequal size. Two mirror solutions fit equally well: star A 0.65 times as large as star B, or 1.3 times. Equal stars fit almost as well. The misfit differs by only 5 ± 8.

**The spectra decide it.** At closest approach, star A comes towards us and star B moves away. In all 10 spectra taken then, the lines that move away are the stronger ones. On the long side of the orbit the stars have changed direction, and star B is again the stronger in all 23 spectra. So star B is the larger one. In units of the distance between the stars:

| | Star A | Star B |
|---|---|---|
| Finding | 0.150 | 0.150 |
| This check | 0.116 | 0.179 |
| In solar radii, about | 4 | 6 |

Zasche et al. (2018), cited in the finding, also found unequal stars (0.159 and 0.085). Their table seems to give the larger size to the star hidden at the finding's second eclipse, which is our star A. The spectra do not agree with that. Eclipses of this kind allow such a swap.

## What changes for the finding

**Very little, and that is good news for it.** With the unequal stars:

- The axis turns by 0.76 ± 0.05 degrees a year, against 0.73 ± 0.04 with equal stars in our fit and 0.72 ± 0.04 in the finding.
- The depths for 1991 are 0.031 and 0.094 mag. Hipparcos saw 0.027 ± 0.006 and 0.098 ± 0.011.
- The second eclipse vanishes around 2066 and returns around 2198. With equal stars we get 2064 and 2206.
- Tides should turn the axis about 10 to 25% faster than for equal stars of the same total mass. That stays inside the range the finding gives.

## Controls

- **Planted stars.** We made spectra of two B stars with known speeds and light, at Gaia's dates and with its noise. Pairs of equal brightness came back with a light ratio of 0.8 to 1.2. Pairs with a ratio of 2.5 came back between 1.6 and 4.2.
- **Redrawn dates.** In 36 random redraws of the dates the light ratio was never below 1.6.
- **Both orders allowed.** In a map over both swings we let the ratio run from 0.25 to 4. Star B came out at least as bright at every point.
- **Real template stars.** With spectra of other B stars in place of free ones, the ratio is 2.6 for swings of 155 and 130 km/s.
- **Edge darkening.** Two other values change the turn by at most 0.01 degrees a year.

## Tests that did not settle anything

- **Exact masses.** The lines are broad and always overlap. The two swings trade against each other: 163 and 131 km/s fit, but 98 and 153 fit as well when both spectra are free. We prefer the first. Only there do both sides of the orbit give the same line strengths, and the brighter star is also the heavier one. In the planted tests single swings were off by 20 km/s or more, a few by up to 60.
- **The turn itself.** Gaia's spectra give the axis to about 8 degrees, and it turns by less than one a year. They do not measure the rate.

## Limits

- The light ratio assumes that both stars have similar spectra. The eclipses support this: the surfaces are equally bright within a few percent.
- The template stars do not match the spectra perfectly, which adds errors we cannot count.
- We used the finding's own TESS table, not new photometry. Eclipses with gaps were left out, so 66 of 71 were used.

## Next steps

- A few spectra with higher resolution and a wider range, taken near closest approach, would give both masses to a few percent. The stars then move apart by about 380 km/s.
- With masses and the two sizes, the turn would become a real test of the inner structure of B stars.
