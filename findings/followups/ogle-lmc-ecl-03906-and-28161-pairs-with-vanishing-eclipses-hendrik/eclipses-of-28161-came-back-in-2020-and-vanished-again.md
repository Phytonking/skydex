---
parent: ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik
id: eclipses-of-28161-came-back-in-2020-and-vanished-again
title: "The lost eclipses of OGLE-LMC-ECL-28161 came back in 2020 and vanished again by 2025"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "TESS shows the eclipses of the second pair again from 2020 to 2023, up to 18% deep, and none in 2025. An orbit whose tilt swings every 9.5 years fits, and 1993 MACHO light supports it. The next eclipses should start around the beginning of 2029."
reproduce:
  command: cd findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/run.sh
      label: "Runs every test"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/two.py
      label: "Shapes and sizes of both pairs in OGLE"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/two.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/a3906.py
      label: "Pair A of 03906 in late years"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/a3906.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/tess2.py
      label: "Reads TESS cutouts"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/lc28.py
      label: "TESS light of 28161"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/dip2.py
      label: "Depth and time of the dips"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/dip2.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/dips_28161.csv
      label: "All dips"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/wrong.py
      label: "Dips at wrong phases"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/wrong.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/fold2.py
      label: "Plain fold"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/fold2.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/t3906.txt
      label: "TESS test of 03906"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/tilt.py
      label: "Orbit that swings and turns"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/tilt2.py
      label: "Families, seasons, ranges"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/tilt2.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/fore.py
      label: "Forecast test"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/fore.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/clock1.py
      label: "Clock of pair 1"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/clock1.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/macho28.py
      label: "MACHO light"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/macho28.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/m3.py
      label: "MACHO against the orbits"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/m3.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/ids.txt
      label: "MACHO comparison stars"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/plot.py
      label: "Plot data"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/sizes.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/p_macho.csv
      label: "Plot: MACHO"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/p_ogle.csv
      label: "Plot: OGLE"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/p_tess.csv
      label: "Plot: TESS"
    - path: findings/followups/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/code/eclipses-of-28161-came-back-in-2020-and-vanished-again/p_model.csv
      label: "Plot: orbit"
  data_inputs: "OGLE-III, OGLE-IV, MACHO (NCI Australia), Gaia DR4 (ESA), TESS cutouts (MAST)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Depth of the eclipses of pair 2 (%)"
  series:
    - label: "MACHO (1993: single exposures; later: deepest dip at any phase)"
      color: "#7C3AED"
      style: points
      points:
        - [1993.12, 14.4]
        - [1993.32, 10.2]
        - [1993.62, 13.0]
        - [1993.81, 7.4]
        - [1997.04, 2.6]
        - [1999.06, 4.5]
    - label: "OGLE"
      color: "#2563EB"
      style: points
      points:
        - [2010.27, 1.4]
        - [2010.94, 10.2]
        - [2011.22, 9.3]
        - [2012.02, 15.7]
        - [2013.1, 13.3]
        - [2015.3, -1.0]
        - [2017.24, 0.5]
        - [2018.97, -0.1]
        - [2023.74, 4.3]
    - label: "TESS"
      color: "#D97706"
      style: points
      points:
        - [2018.73, 0.2]
        - [2019.11, -0.3]
        - [2020.6, 11.5]
        - [2020.88, 12.7]
        - [2021.06, 15.2]
        - [2021.44, 15.4]
        - [2023.11, 11.3]
        - [2023.36, 8.6]
        - [2023.64, 4.6]
        - [2025.16, 0.5]
        - [2025.55, -0.1]
        - [2025.83, 0.0]
    - label: "Orbit fitted to 2010 to 2025"
      color: "#059669"
      style: line
      points:
        - [1990.0, 0.0]
        - [1990.25, 0.0]
        - [1990.5, 0.0]
        - [1990.75, 0.0]
        - [1991.0, 0.0]
        - [1991.25, 0.7]
        - [1991.5, 2.5]
        - [1991.75, 5.1]
        - [1992.0, 8.3]
        - [1992.25, 11.6]
        - [1992.5, 13.5]
        - [1992.75, 14.7]
        - [1993.0, 15.3]
        - [1993.25, 15.3]
        - [1993.5, 15.4]
        - [1993.75, 15.3]
        - [1994.0, 15.1]
        - [1994.25, 14.3]
        - [1994.5, 12.8]
        - [1994.75, 10.8]
        - [1995.0, 8.3]
        - [1995.25, 5.5]
        - [1995.5, 2.8]
        - [1995.75, 0.8]
        - [1996.0, 0.1]
        - [1996.25, 0.0]
        - [1996.5, 0.0]
        - [1996.75, 0.0]
        - [1997.0, 0.0]
        - [1997.25, 0.0]
        - [1997.5, 0.0]
        - [1997.75, 0.0]
        - [1998.0, 0.0]
        - [1998.25, 0.0]
        - [1998.5, 0.0]
        - [1998.75, 0.0]
        - [1999.0, 0.0]
        - [1999.25, 0.0]
        - [1999.5, 0.0]
        - [1999.75, 0.0]
        - [2000.0, 0.0]
        - [2000.25, 0.0]
        - [2000.5, 0.3]
        - [2000.75, 1.7]
        - [2001.0, 4.0]
        - [2001.25, 6.8]
        - [2001.5, 9.6]
        - [2001.75, 11.9]
        - [2002.0, 13.7]
        - [2002.25, 14.9]
        - [2002.5, 15.2]
        - [2002.75, 15.4]
        - [2003.0, 15.4]
        - [2003.25, 15.3]
        - [2003.5, 14.9]
        - [2003.75, 14.0]
        - [2004.0, 12.4]
        - [2004.25, 10.3]
        - [2004.5, 7.7]
        - [2004.75, 5.0]
        - [2005.0, 2.4]
        - [2005.25, 0.7]
        - [2005.5, 0.0]
        - [2005.75, 0.0]
        - [2006.0, 0.0]
        - [2006.25, 0.0]
        - [2006.5, 0.0]
        - [2006.75, 0.0]
        - [2007.0, 0.0]
        - [2007.25, 0.0]
        - [2007.5, 0.0]
        - [2007.75, 0.0]
        - [2008.0, 0.0]
        - [2008.25, 0.0]
        - [2008.5, 0.0]
        - [2008.75, 0.0]
        - [2009.0, 0.0]
        - [2009.25, 0.0]
        - [2009.5, 0.0]
        - [2009.75, 0.0]
        - [2010.0, 0.5]
        - [2010.25, 2.0]
        - [2010.5, 4.5]
        - [2010.75, 7.3]
        - [2011.0, 10.0]
        - [2011.25, 12.3]
        - [2011.5, 13.9]
        - [2011.75, 14.9]
        - [2012.0, 15.3]
        - [2012.25, 15.2]
        - [2012.5, 15.3]
        - [2012.75, 15.2]
        - [2013.0, 14.8]
        - [2013.25, 13.7]
        - [2013.5, 12.1]
        - [2013.75, 9.9]
        - [2014.0, 7.2]
        - [2014.25, 4.5]
        - [2014.5, 2.0]
        - [2014.75, 0.6]
        - [2015.0, 0.0]
        - [2015.25, 0.0]
        - [2015.5, 0.0]
        - [2015.75, 0.0]
        - [2016.0, 0.0]
        - [2016.25, 0.0]
        - [2016.5, 0.0]
        - [2016.75, 0.0]
        - [2017.0, 0.0]
        - [2017.25, 0.0]
        - [2017.5, 0.0]
        - [2017.75, 0.0]
        - [2018.0, 0.0]
        - [2018.25, 0.0]
        - [2018.5, 0.0]
        - [2018.75, 0.0]
        - [2019.0, 0.0]
        - [2019.25, 0.1]
        - [2019.5, 0.6]
        - [2019.75, 2.4]
        - [2020.0, 5.1]
        - [2020.25, 7.9]
        - [2020.5, 10.5]
        - [2020.75, 12.6]
        - [2021.0, 14.1]
        - [2021.25, 15.0]
        - [2021.5, 15.2]
        - [2021.75, 15.3]
        - [2022.0, 15.2]
        - [2022.25, 15.2]
        - [2022.5, 14.7]
        - [2022.75, 13.5]
        - [2023.0, 11.7]
        - [2023.25, 9.4]
        - [2023.5, 6.7]
        - [2023.75, 4.0]
        - [2024.0, 1.7]
        - [2024.25, 0.3]
        - [2024.5, 0.0]
        - [2024.75, 0.0]
        - [2025.0, 0.0]
        - [2025.25, 0.0]
        - [2025.5, 0.0]
        - [2025.75, 0.0]
        - [2026.0, 0.0]
        - [2026.25, 0.0]
        - [2026.5, 0.0]
        - [2026.75, 0.0]
        - [2027.0, 0.0]
        - [2027.25, 0.0]
        - [2027.5, 0.0]
        - [2027.75, 0.0]
        - [2028.0, 0.0]
        - [2028.25, 0.0]
        - [2028.5, 0.0]
        - [2028.75, 0.1]
        - [2029.0, 0.8]
        - [2029.25, 3.0]
        - [2029.5, 5.6]
        - [2029.75, 8.4]
        - [2030.0, 10.9]
        - [2030.25, 12.9]
        - [2030.5, 14.3]
        - [2030.75, 15.0]
        - [2031.0, 15.2]
        - [2031.25, 15.3]
        - [2031.5, 15.3]
        - [2031.75, 15.2]
        - [2032.0, 14.4]
        - [2032.25, 13.2]
        - [2032.5, 11.4]
        - [2032.75, 9.0]
        - [2033.0, 6.3]
        - [2033.25, 3.6]
        - [2033.5, 1.3]
        - [2033.75, 0.1]
        - [2034.0, 0.0]
        - [2034.25, 0.0]
        - [2034.5, 0.0]
evidence:
  - label: "Return in TESS"
    value: "11 to 18% deep in 2020 to 2021, 5 to 7% in late 2023, none in 2025"
  - label: "Tilt swing"
    value: "9.46 years (95%: 9.39 to 9.56) in the best family of orbits"
  - label: "Turn of the long axis"
    value: "40.9 degrees per year; eccentricity 0.098"
  - label: "MACHO, 1993"
    value: "four faint exposures at the predicted dip, about 2.5 hours early; better than all of 2,000 shuffles"
  - label: "Next eclipse season"
    value: "about 2028.8 to 2033.8"
---

## Findings

**The entry's main claim about OGLE-LMC-ECL-28161 holds, and its "possible return" is real. TESS shows the lost eclipses of the second pair again in 2020, up to 18% deep. By 2025 they are gone again. An orbit whose tilt swings with a period of about 9.5 years fits this. It also places eclipses in 1993, where old MACHO light, which was not used for the fit, shows them.**

This report is mostly about 28161. A short part on OGLE-LMC-ECL-03906 is below.

### The eclipses came back and left again

We fitted a V-shaped dip with free depth and free time to each of 31 TESS sectors. Pair 1 (1.0336 days) was removed at the same time. The table shows both dips of pair 2 (3.0335 days). Errors are about 1% per sector.

| Years | Source | Depth of dip 1 | Depth of dip 2 |
|---|---|---|---|
| 2012 | OGLE | 17.6 ± 0.8% | 14.1 ± 0.8% |
| 2015 to 2018 | OGLE | 0.3 ± 0.8% | −1.0 to 0.8% |
| 2018.6 to 2019.2 | TESS, 8 sectors | about 0% | about 0% |
| 2020.6 to 2021.0 | TESS, 5 sectors | 11 to 16% | 8 to 14% |
| 2021.0 to 2021.5 | TESS, 4 sectors | 16 to 18% | 14 to 15% |
| 2023.1 | TESS | 12% | 11% |
| 2023.3 to 2023.4 | TESS, 2 sectors | 10% | 9% |
| 2023.6 to 2023.7 | TESS, 3 sectors | 5 to 7% | 3 to 5% |
| 2023.7 | OGLE | 4.4 ± 1.1% | 4.3 ± 1.0% |
| 2025.1 to 2026.0 | TESS, 8 sectors | about 0% | about 0% |

**Why the entry could not confirm this.** The dips moved. On a fixed 3.0335-day clock, dip 1 went from phase 0.28 in 2012 to 0.32 in 2021 and 0.35 in 2023. That is a shift of about 5 hours in total. With the clock of 2012, OGLE shows only 26 ± 7% of the old depth after 2021. At the right times the eclipses are clear.

**It is this star.** TESS cannot separate the bright neighbour 2.9 arcsec away. OGLE can, and in 2023 it sees the dips on our star with the same times and similar depths.

### An orbit that swings and turns

We fitted all OGLE, Gaia and TESS light near the dips (9,655 points) with two round stars. The tilt of the orbit swings evenly, and the long axis of the orbit turns evenly.

| Quantity | Best fit | 95% range |
|---|---|---|
| Period of the tilt swing | 9.46 years | 9.39 to 9.56 |
| Turn of the long axis | 40.9 degrees per year (once in 8.8 years) | 40.3 to 41.7 |
| Eccentricity | 0.098 | 0.096 to 0.100 |
| Largest tilt away from edge-on | about 30 degrees | |
| Eclipse seasons | 2009.9 to 2014.9, 2019.3 to 2024.3 | |
| **Next season** | **2028.8 to 2033.8** | start 2028.6 to 2029.0 |

The ranges hold only if this family of orbits is right. The other families we found fit worse:

| Family | Swing | Turn (degrees per year) | Misfit |
|---|---|---|---|
| Best | 9.5 years | 41 | 37,764 |
| Long swing | 17.8 years | 41 | 37,828 |
| Slow turn | 9.6 years | 13 | 37,867 |
| Long swing, slow turn | 20.2 years | 13 | 37,957 |
| Medium swing | 13.9 years | 42 | 38,097 |
| No eclipses | | | 42,082 |

The best orbit has nearly the same period for the swing and the turn. We did not ask for that. A pull from the other pair would do both at a similar rate, so this fits the entry's idea.

### Two tests on light the fit had not seen

**Forecast of 2023 to 2025.** We fitted only light from before 2021.7, from 108 random starts. The three best solutions all have a swing of 9.4 to 9.6 years. They predict the later light almost as well as a fit to all light (17,706 to 17,799, against 17,594; no eclipses: 18,314). The next solutions, with other swings or turns, do worse than no eclipses.

**MACHO, 1992 to 2000.** The star is MACHO 55.3008.33. Run backwards, the orbit has eclipses until about 1996, and then none until 2000.

- In 1993, four exposures at phase 0.71 to 0.75 are 7 to 14% too faint. The orbit puts a dip at phase 0.76 to 0.77 in that year.
- With a clock shift of up to 0.08 allowed, the predicted light improves the misfit by 46.5. In 2,000 shuffles of the light, the best was 32.1.
- In 113 light curves of other stars, the four exposures look normal (typical shift below 0.2 of the scatter). The two closest neighbours are not faint either, except for one value in one colour (0.12 mag, about twice the scatter).
- From 1996 to 2000 (240 exposures) we find no clear dip at any phase. The deepest is 4.5 ± 1.2% in one two-year block.

**One mismatch.** The 1993 dips come about 2.5 hours (0.035 of a cycle) before the best orbit says. When we fit all light together, the orbit cannot remove this shift. An orbit that does not turn quite evenly could explain it. We did not test that. So MACHO supports the season of 1993, but not the exact clock.

MACHO also does not decide between a swing of 9.5 and one of about 19.6 years. Both have eclipses in 1993. The later light prefers 9.5 years. Both families put the start of the next season near 2029.0 when MACHO is included.

### OGLE-LMC-ECL-03906

Our OGLE depths agree with the entry: pair B fades to zero, and pair A grows and fades. One detail: the entry says pair A shows "hardly any" eclipses since 2016. Two OGLE values in 2017 are still 0.13 and 0.10 mag faint at the second eclipse (phase 0.55). The first eclipse (phase 0.96 to 0.98) was already weak in 2016 and 2017. From 2019 to 2023 it still shows 0.03 to 0.06 mag, while the second one is almost always near zero. So the two eclipses did not end together. This rests on few values, and the first eclipse may also have moved a little.

TESS cannot test this star. The light is too noisy, and planted eclipses were not recovered.

## Controls

- **Pair 1 of 28161** keeps 90 to 106% of its size in all OGLE blocks.
- **Wrong phases.** The same dip fit at two phases without eclipses gives a median of 0.8%, with 90% of values between −2.0 and 2.1%.
- **Wrong clock.** In OGLE, pair 2 at shifted clocks gives values around zero in every block.
- **No template.** A plain fold of the TESS light shows the two dips in 2020 to 2023 only.

## Tests that did not settle anything

- **Direction of the turn.** An orbit that turns the other way fits only 18 to 20 worse. We would not call the direction known.
- **Are the two pairs bound?** From the swing we expect a mutual orbit of very roughly 60 days, which would move the eclipses of pair 1 by about 3 minutes. TESS shows no such wave. But planted waves were found only from 4 to 6 minutes, so this is no evidence against it.

## Limits

- The stars are round in our model, and swing and turn are steady. Real orbits of this kind can wobble more.
- We removed a few TESS points more than 30% off at the edges of data gaps for the depth table. The orbit fit kept them, with almost no weight. Before that, one dip in sector 61 was missed.
- TESS depths depend on our brightness scale, since most light in the pixels comes from other stars.
- The MACHO dips rest on four exposures, and we chose to look at the lowest points first. The shuffle test uses all exposures.
- We looked for families of orbits with random starts. Others may exist.

## Next steps

- Watch for the return near the start of 2029. Weak dips should come first and deepen until about 2031.
- Spectra of 28161, to see whether the two pairs move around each other.
- A full model of four stars, which could test the 2.5-hour shift.
