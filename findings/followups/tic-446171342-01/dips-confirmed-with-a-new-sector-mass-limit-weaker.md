---
parent: tic-446171342-01
id: dips-confirmed-with-a-new-sector-mass-limit-weaker
title: "TIC 446171342.01: dips confirmed with a new sector, but the mass limit is weaker"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own light from 13 TESS sectors shows the dips at 29.9 sigma in a blind search. Sector 21, not used before, has four dips right on time. The light is lost on this star. Our mass limit from Gaia spectra is 137 to 248 Jupiters, not 95."
reproduce:
  command: cd findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/cfg.py
      label: "Settings of the star"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/clock.py
      label: "Sun correction"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/lc.py
      label: "Own TESS light"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/lc.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/dips.py
      label: "Strength of every dip"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/dips.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/blind.py
      label: "Blind search"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/blind.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/shuf.py
      label: "Shuffled copies"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/shuf.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/phase.py
      label: "Other starting times"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/phase.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/clockfit.py
      label: "Clock in every sector"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/clockfit.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/second.py
      label: "Second eclipse"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/second.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/scene.py
      label: "Place of the lost light"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/scene.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/size.py
      label: "Shape and size"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/size.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/ztf.py
      label: "Depth in ZTF light"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/ztf.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/rv.py
      label: "Swing in 38 Gaia spectra"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/rv.txt
      label: "Output"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/p_fold_a.csv
      label: "Plot: folded light"
    - path: findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/p_fit_a.csv
      label: "Plot: fitted dip"
  data_inputs: "TESS full-frame cutouts (MAST); Gaia DR4 stars and epoch spectra (ESA); ZTF light curves (IRSA)"
evidence:
  - label: "Blind search"
    value: "5.810 days at 29.9 sigma; upside down 8.6, shuffled 7.1 at most"
  - label: "Sector 21, not used before"
    value: "4 dips, -0.1 +- 3.8 minutes from the clock"
  - label: "Place of the lost light"
    value: "2.8 arcsec from the star; faint neighbours at 16 and 22 arcsec excluded"
  - label: "Radius"
    value: "1.14 +- 0.07 Jupiters"
  - label: "Mass limit (95%)"
    value: "137 Jupiters, or 248 with the larger error; entry 95"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-446171342-01/code/dips-confirmed-with-a-new-sector-mass-limit-weaker/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Change of light (ppm)"
    series:
      - label: "49 dips folded, this check"
        style: points
        points:
          [[-11.51, 935], [-10.51, 261], [-9.52, -226], [-8.51, -846], [-7.51, 116], [-6.51, -430], [-5.51, -123], [-4.51, -304],
           [-3.51, -302], [-2.51, 555], [-1.52, -1979], [-0.51, -16898], [0.49, -16004], [1.49, -1579], [2.49, 342], [3.48, 903],
           [4.49, 42], [5.49, -902], [6.49, 267], [7.49, 341], [8.49, -49], [9.49, -811], [10.49, 730], [11.48, -896]]
      - label: "Fitted dip"
        style: line
        points:
          [[-12, 0], [-1.6, 0], [-1.4, -1359], [-1.2, -6341], [-1, -12326], [-0.8, -15718], [-0.6, -16804], [-0.4, -17380],
           [-0.2, -17668], [0, -17744], [0.2, -17627], [0.4, -17289], [0.6, -16635], [0.8, -15367], [1, -11214], [1.2, -5161],
           [1.4, -749], [1.6, 0], [12, 0]]
---

## Findings

**The dips are real, they come from this star, and they keep perfect time. We made our own light curves from 13 TESS sectors, one more than the entry. A blind search finds the 5.81-day period at 29.9 sigma. We cannot repeat the tight mass limit of the entry, so a small star is less firmly ruled out than the entry says.**

| | Entry | This check |
|---|---|---|
| TESS sectors | 12 | 13 (sector 21 is new) |
| Dips used | 51 | 49 |
| Period (days) | 5.8098727 ± 0.0000081 | 5.8098706 ± 0.0000125 |
| Depth in the middle | 15.3 ± 0.3 ppt (mean of the dips) | 16.7 ppt (light of other stars taken off) |
| Length | about 2.7 h | 2.67 (2.60 to 2.76) h |
| Size ratio | 0.121 | 0.124 (0.121 to 0.128) |
| Radius (Jupiters) | about 1.1 | 1.14 ± 0.07 |
| Mass limit (95%) | 95 Jupiters | 137, or 248 with our larger error |

We did not use some dips of the entry, because they lie too close to a gap in the data.

### Sector 21

The entry does not use this sector. Four full dips fall in it. They are all there, and they come on time (−0.1 ± 3.8 minutes). This is a fair forecast test of the entry's clock. Over all 13 sectors, the entry's clock fits with chi-square 7.1 for 13.

### Where the light is lost

We built a picture of each sector from all Gaia stars in the field. The lost light lies 2.8 arcsec from the star, a seventh of a TESS pixel. Two faint stars stand 16 and 22 arcsec away. We planted dips on them as a test. Those come out 16 and 26 arcsec from our star, not 3. So neither of them makes the dips.

## Controls

- **Blind search, 4 to 20 days.** The real light gives 29.9 sigma. Upside down it gives 8.6. With the dips cut out, 18 shuffled copies reach at most 7.1.
- **Two halves.** The sectors of 2019 and 2020 alone find 5.810 days. At the times that follow, the later sectors show the dips at 21.9 sigma. At 400 other phases they never pass 3.0. The same works the other way round.
- **Odd and even dips.** 14.3 and 13.2 ppt in our small pixel circle. They agree within the errors.
- **Second eclipse.** None at any phase. At phase 0.5 we find 0.02 ± 0.45 ppt. The weak bump of the entry at phase 0.64 is not in our light (−0.5 sigma).
- **Red light from the ground (ZTF).** 14.0 ± 5.6 ppt, from 10 points in the dips. We took the error from other phases. It agrees with TESS.

## Mass from Gaia's spectra

Gaia took 38 spectra of the star. Each one is far too faint to give a speed. We fitted the calcium lines in all of them together, moving on the clock of the dips.

- The lines are there at 11.8 sigma. The mean speed is −8 km/s, near Gaia's own value of −6.3.
- The swing is 3.6 ± 6.1 km/s, so we see no motion. Planted swings of 12, 20 and 30 km/s come back right.
- The 95% limit is 15 km/s, or 137 Jupiter masses. When we draw the spectra at random, the swing scatters by 11.7 km/s. With that error the limit is 25 km/s, or 248 Jupiter masses.

The entry gives a swing of −1.0 ± 5.3 km/s and a limit of 95 Jupiters. Our swing agrees. Our limit is weaker, because our best value happens to be positive and our error is larger. A star of 0.1 Suns is about as wide as Jupiter. Its swing would be about 12 km/s, and our data do not exclude that.

## Tests that did not settle anything

- **Star density.** For a round orbit the dips ask for 2.3 (1.7 to 2.7) times the Sun's density. The star has about 1.1. The entry found the same. But 7% of our fits lie below 1.3, so this is a mild hint of a stretched orbit, no more.
- **ZTF infrared light.** Only one point lies in a dip.

## Limits

- We used the same TESS images as the entry, apart from sector 21.
- The offset of 2.8 arcsec is larger than the scatter of our planted dips (0.6 arcsec). We think it comes from our simple model of the star's shape, which we also used for the planted dips.
- Our first two position tests put the lost light 23 and 27 arcsec off. They did not allow each sector its own level of background light. Single sectors already pointed at the star. After the fix, no single sector changes the result.
- We did not repeat the false-alarm odds of 6.4%. We also cannot rule out a faint companion star closer than a few arcsec.

## Next steps

- Two or three speeds from a larger telescope would tell a planet from a small star. A swing of 12 km/s is easy to see, even for a star this faint.
- The next dips on Earth's clocks are on 5 January 23:42, 11 January 19:08 and 17 January 2027 14:34 UTC.
