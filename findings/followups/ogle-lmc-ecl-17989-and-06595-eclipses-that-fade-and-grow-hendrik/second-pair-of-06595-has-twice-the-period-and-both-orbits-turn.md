---
parent: ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik
id: second-pair-of-06595-has-twice-the-period-and-both-orbits-turn
title: "The second pair of OGLE-LMC-ECL-06595 has twice the period, and the orbits in both stars turn"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The changing eclipses hold. But the second pair of 06595 has a period of 5.2994 days, not 2.6497, with two different eclipses. MACHO shows none in the 1990s. In both stars the second orbit is stretched and turns, so its eclipses also move."
reproduce:
  command: cd findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/run.sh
      label: "Runs every test"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/two.py
      label: "Reads OGLE, first shapes"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/tess2.py
      label: "Reads TESS cutouts"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/lc28.py
      label: "TESS light curves"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/per06.py
      label: "Period of the second pair of 06595"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/per06.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/trk.py
      label: "Place of both eclipses by year"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/trk.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/orb06.py
      label: "Orbit that swings and turns"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/alt.py
      label: "Simpler orbits"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/alt.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/boot6.py
      label: "Error ranges"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/boot6.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/dep6.py
      label: "Depth by year in the first orbit"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/dep6.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/unseen.py
      label: "TESS and MACHO against the orbit"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/unseen.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/plantT.py
      label: "Planted eclipses in TESS"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/plantT.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/joint6.py
      label: "Fit with MACHO, planted eclipses in MACHO"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/joint6.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/o17.py
      label: "Orbit of the second pair of 17989"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/o17.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/c17.py
      label: "Shuffles, ranges, depth by year for 17989"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/c17.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/f17.py
      label: "Dips of 17989 without a model"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/f17.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/plot.py
      label: "Plot data"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/depth06.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/p_macho.csv
      label: "Plot: MACHO"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/p_ogle.csv
      label: "Plot: OGLE"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/p_tess.csv
      label: "Plot: TESS"
    - path: findings/followups/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/code/second-pair-of-06595-has-twice-the-period-and-both-orbits-turn/p_model.csv
      label: "Plot: orbit"
  data_inputs: "OGLE-III, OGLE-IV, MACHO (NCI Australia), Gaia DR4 (ESA), TESS cutouts (MAST)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Mean depth of the 5.30-day eclipses of 06595 (%)"
  series:
    - label: "MACHO"
      color: "#7C3AED"
      style: points
      points:
        - [1994.52, -0.8]
        - [1997.91, 0.5]
    - label: "OGLE"
      color: "#2563EB"
      style: points
      points:
        - [2003.89, 4.9]
        - [2007.82, 2.8]
        - [2011.03, 2.5]
        - [2012.06, 4.8]
        - [2013.17, 4.7]
        - [2015.36, 6.4]
        - [2017.22, 10.0]
        - [2019.65, 10.1]
        - [2022.84, 12.1]
        - [2023.08, 10.9]
        - [2024.04, 11.9]
    - label: "TESS, corrected by planted eclipses"
      color: "#D97706"
      style: points
      points:
        - [2018.96, 9.8]
        - [2021.05, 10.0]
        - [2023.34, 6.5]
        - [2025.57, 6.2]
    - label: "Orbit fitted to OGLE, Gaia and MACHO"
      color: "#059669"
      style: line
      points:
        - [1993.0, 0.4]
        - [1996.0, 0.4]
        - [1999.0, 0.6]
        - [2002.0, 1.1]
        - [2005.0, 1.9]
        - [2008.0, 3.0]
        - [2010.0, 3.9]
        - [2012.0, 5.0]
        - [2014.0, 6.3]
        - [2016.0, 7.6]
        - [2018.0, 9.2]
        - [2020.0, 10.8]
        - [2022.0, 12.4]
        - [2024.0, 13.4]
        - [2026.0, 13.3]
        - [2028.0, 11.7]
        - [2030.0, 10.0]
        - [2033.0, 7.5]
        - [2036.0, 5.1]
        - [2040.0, 2.5]
evidence:
  - label: "Period of the second pair of 06595"
    value: "5.2994 days; even and odd 2.65-day cycles show dips about 3 hours apart"
  - label: "Orbit of 06595, pair 2"
    value: "eccentricity 0.12, turning by 5.5 degrees per year (95%: 4.2 to 7.8)"
  - label: "Eclipses got deeper"
    value: "constant tilt fits worse by 204; MACHO 1992 to 2000: 0 within 1%"
  - label: "Orbit of 17989, pair 2"
    value: "eccentricity 0.33, turning by 19.7 degrees per year (95%: 18.8 to 21.7)"
  - label: "Shuffled light, 17989"
    value: "best improvement 27, real light 288"
---

## Findings

**The eclipses of both stars do change, as the entry says. But the second pair of OGLE-LMC-ECL-06595 has the wrong period: it is 5.2994 days, not 2.6497. In both stars, the second pair has a stretched orbit whose long axis turns. So its eclipses change their depth and also their place in the cycle.**

### 06595: the period is twice as long

OGLE has 2,447 points of this star since late 2022. We folded them with 2.6497 days and compared even and odd cycles.

| Place in the 2.65-day cycle | Even cycles | Odd cycles |
|---|---|---|
| 0.01 before the centre | −0.8% | −12.9% |
| at the centre | −2.9% | −11.8% |
| 0.04 after | −12.9% | −2.7% |
| 0.06 after | −9.9% | −0.7% |

These are two different eclipses, about 13 to 14% and 13% deep. They follow each other after 2.5 and 2.8 days. With 2.65 days, they fall almost on top of each other, about 3.4 hours apart. So the pair has two nearly equal stars and an orbit of 5.2994 days.

TESS, which we did not use for the orbit, agrees. The best match of its light is at the predicted times. Half a cycle away, where 2.65 days would do equally well, the match is less than half as good.

### 06595: the orbit

We fitted all OGLE and Gaia light with two round stars, a tilt that swings evenly and a long axis that turns evenly.

| Quantity | OGLE and Gaia (95%) | With MACHO (95%) |
|---|---|---|
| Eccentricity | 0.122 (0.100 to 0.142) | 0.123 (0.098 to 0.147) |
| Turn (degrees per year) | 5.5 (4.2 to 7.8) | 5.4 (4.2 to 8.3) |

| Model | Misfit |
|---|---|
| Everything free | 3,531 |
| Constant tilt | 3,735 |
| No turn | 3,763 |
| Round orbit | 5,042 |
| No eclipses | 7,785 |

A constant tilt fits clearly worse. So the main claim holds: the eclipses really got deeper, they did not only move.

### 06595: how deep, and when

We measured the dips at the places where the orbit puts them.

| Years | Source | Mean depth of both eclipses |
|---|---|---|
| 1992 to 1996 | MACHO | −0.8 ± 0.8% |
| 1996 to 2000 | MACHO | 0.5 ± 0.8% |
| 2001 to 2005 | OGLE | 4.9 ± 1.3% |
| 2005 to 2009 | OGLE | 2.8 ± 1.3% |
| 2009 to 2011 | OGLE | 2.5 ± 1.2% |
| 2011 to 2012 | OGLE | 4.8 ± 1.2% |
| 2012 to 2014 | OGLE | 4.7 ± 1.7% |
| 2014 to 2016 | OGLE | 6.4 ± 1.9% |
| 2016 to 2018 | OGLE | 10.0 ± 1.8% |
| 2018 to 2020 | OGLE | 10.1 ± 2.1% |
| 2020 to 2022 | OGLE | 12.1 ± 1.6% |
| 2023 to 2024 | OGLE | 11.9 ± 0.4% |

- **1990s: absent.** MACHO (star 10.3922.41, 400 exposures) shows no dip deeper than about 2% at any phase. We planted eclipses at 20 other times and got back 96% of their depth.
- **2001 to 2012: perhaps weak, not zero.** The entry gives 0.00 mag before 2012. At the right places we find 3 to 5%. Each block alone is only 2 to 4 sigma, and the same data helped to set the places. So this is a hint.
- **Since 2012: rising.** The rise is slower than the entry's table suggests, which has the full depth from 2015.

**A forecast that failed.** From OGLE and Gaia alone, our best orbit had eclipses of 8 to 13% in the 1990s. MACHO excludes that. The tilt was not well known from the later light. With MACHO included, the eclipses are deepest around 2024 to 2026 and then get weaker, but the 95% range for 2033 is still 4 to 13%. We give no date for their end.

### 17989: the second pair moves, too

The entry has eclipses of the 2.909-day pair only from about 2010 to 2016, at one fixed phase. The dips moved away from that phase. This table needs no model. It gives the median light in narrow windows (phase from JD 2456000).

| Years | Phase 0.72 | 0.65 | 0.01 | 0.045 |
|---|---|---|---|---|
| 2011 | −5.9% | 1.0% | −0.1% | −4.1% |
| 2011.6 to 2012.6 | −8.5% | −0.3% | −7.0% | −2.8% |
| 2012.6 to 2014.6 | −14.2% | 0.2% | −3.4% | 0.1% |
| 2014.6 to 2016.6 | −2.1% | −10.7% | −4.5% | 0.4% |
| 2016.6 to 2018.6 | 0.8% | 0.2% | 2.5% (one value) | −5.6% |
| 2018.6 to 2025 | 0.8% | 1.4% | 0.9% | −0.6% |

There are two eclipses per orbit, and the first one moved from 0.72 to 0.65 within three years. The same kind of orbit fits:

| Quantity | Best fit | 95% range |
|---|---|---|
| Eccentricity | 0.33 | 0.31 to 0.35 |
| Turn | 19.7 degrees per year (once in 18 years) | 18.8 to 21.7 |

It improves the misfit by 288 compared with no eclipses, and by 111 compared with an orbit that does not turn. In 15 sets of shuffled light, the best improvement was 27. In this orbit the eclipses fade until about 2020, so they last a little longer than the entry says.

**The first pair** (0.8685 days) fades as the entry says. Its size, in percent of its shape around 2010 to 2014:

| 2002 to 2006 | 2008 | 2011 | 2012 | 2013 | 2015 | 2017 | 2020 | 2023 |
|---|---|---|---|---|---|---|---|---|
| 141 to 147 | 138 | 110 | 101 | 75 | 57 | 42 | 19 ± 7 | 21 ± 9 |

Gaia (2014 to 2020) gives 28 ± 7, which roughly fits this decline. The fading may have stopped since 2020, but the errors are too large to say.

## Controls

- **Wrong places.** Dips measured at five other places of the 5.30-day cycle have medians between −2.5 and 0.3% in OGLE.
- **TESS clock.** The size of the predicted eclipses in TESS is 0.57 ± 0.05. At other clock shifts it scatters by 0.08, with a maximum of 0.23.
- **Random starts.** For 06595, many of 180 starts end in the same orbit. For 17989 only 2 of 135 did, so we ran 90 more starts near it. They gave the same eccentricity and turn.

## Tests that did not settle anything

- **Depth in TESS.** We got back about 80% of planted eclipses. Corrected for this, TESS shows 10% in 2018 to 2021, as expected, but only 6 to 7% in 2022 to 2025, where OGLE has 12%. We do not know why. The star is faint for TESS and its field is crowded, so we trust OGLE here.
- **The swing of the tilt.** Its period stays open for both stars. For 06595, anything from about 65 years up to 150 years, our upper limit, fits. For 17989, 16 and 33 years fit almost equally well.
- **17989 in the 1990s and in TESS.** The star lies outside the MACHO fields as far as we can tell from their centres, and at I = 18 it is too faint for TESS.

## Limits

- The stars are round in our model, and swing and turn are steady.
- A turning long axis has more than one possible cause: the other pair, or the shape of the two stars themselves. We did not separate them.
- We have not shown that the two pairs of each star belong together.
- For 17989 the eclipses rest on few values per block, as the entry says.

## Next steps

- Use 5.2994 days for 06595. Around 2024 the eclipses are at phase 0.42 and 0.90, counted from JD 2456000 with 5.29952 days.
- Watch 17989 near phase 0.35 to 0.39 (2.90945 days from JD 2456000). The best orbit brings eclipses back there within a few years. This is only a weak forecast: the range for 2028 is 0 to 14%.
