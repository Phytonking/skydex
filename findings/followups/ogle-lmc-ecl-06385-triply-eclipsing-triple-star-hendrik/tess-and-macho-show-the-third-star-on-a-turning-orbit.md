---
parent: ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik
id: tess-and-macho-show-the-third-star-on-a-turning-orbit
title: "TESS and MACHO show the third star of OGLE-LMC-ECL-06385 on a stretched orbit that slowly turns"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "TESS sees the 143-day crossings from 2018 to 2025, at the expected times, and MACHO from 1992 to 2000. The second crossing moved by about 25 days in 30 years. An orbit with eccentricity 0.37 that turns by about 2 degrees per year fits 32 crossings."
reproduce:
  command: cd findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/data.py
      label: "Reads the ground and Gaia light"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/dif.py
      label: "Reads TESS cutouts"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/dif2.py
      label: "Brightness scale"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/srch.py
      label: "Blind dip search in TESS"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/srch.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/stat.py
      label: "Chance of the matches"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/stat.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/dips.py
      label: "Dips in ground light"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/dips.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/cand.py
      label: "TESS light around a dip"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/ev.py
      label: "List of crossings"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/ev.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/events.csv
      label: "32 crossings"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/orb.py
      label: "Outer orbit"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/orb.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/chk.py
      label: "Error ranges, wrong periods, shuffles, next crossings"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/chk.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/more.py
      label: "Ranges from the fit, TESS coverage, passages"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/more.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/where.py
      label: "Place of the lost light in TESS"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/where.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/vary.py
      label: "Fits with parts left out"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/vary.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/sense.py
      label: "Forwards or backwards"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/sense.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/plot.py
      label: "Plot data"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/p_macho.csv
      label: "Plot: MACHO"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/p_ogle.csv
      label: "Plot: OGLE"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/p_tess.csv
      label: "Plot: TESS"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/p_model_a.csv
      label: "Plot: orbit, A"
    - path: findings/followups/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/code/tess-and-macho-show-the-third-star-on-a-turning-orbit/p_model_b.csv
      label: "Plot: orbit, B"
  data_inputs: "OGLE-III, OGLE-IV, MACHO (NCI Australia), Gaia DR4 (ESA), TESS cutouts (MAST)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Day in the 143.3-day cycle of the entry"
  series:
    - label: "MACHO"
      color: "#7C3AED"
      style: points
      points:
        - [1992.76, -1.93]
        - [1993.15, -1.42]
        - [1993.43, 101.6]
        - [1993.93, -1.78]
        - [1994.32, -2.35]
        - [1995.0, 99.47]
        - [1995.5, -2.07]
        - [1996.17, 98.45]
        - [1996.56, 99.4]
        - [1996.68, -1.78]
        - [1997.07, -2.22]
        - [1998.52, 99.0]
        - [1999.3, 97.18]
    - label: "OGLE"
      color: "#2563EB"
      style: points
      points:
        - [2016.3, 0.38]
        - [2022.97, 0.41]
        - [2023.17, 74.43]
        - [2023.76, 0.74]
        - [2023.96, 74.49]
        - [2024.15, 0.44]
        - [2024.35, 73.55]
    - label: "TESS"
      color: "#D97706"
      style: points
      points:
        - [2018.65, -0.3]
        - [2018.87, 79.34]
        - [2019.05, 0.91]
        - [2019.27, 82.1]
        - [2019.44, 0.75]
        - [2020.62, -0.22]
        - [2021.01, -0.35]
        - [2021.23, 80.09]
        - [2021.4, 1.0]
        - [2023.57, 74.07]
        - [2025.14, 74.99]
        - [2025.72, 0.56]
    - label: "Orbit, crossing A"
      color: "#059669"
      style: line
      points:
        - [1991.58, -2.15]
        - [1992.76, -2.19]
        - [1993.93, -2.22]
        - [1995.11, -2.22]
        - [1996.29, -2.21]
        - [1997.46, -2.18]
        - [1998.64, -2.14]
        - [1999.82, -2.08]
        - [2000.99, -2.01]
        - [2002.17, -1.93]
        - [2003.35, -1.83]
        - [2004.53, -1.73]
        - [2005.7, -1.61]
        - [2006.88, -1.49]
        - [2008.06, -1.36]
        - [2009.24, -1.21]
        - [2010.41, -1.07]
        - [2011.59, -0.91]
        - [2012.77, -0.75]
        - [2013.95, -0.58]
        - [2015.12, -0.41]
        - [2016.3, -0.23]
        - [2017.48, -0.05]
        - [2018.66, 0.13]
        - [2019.83, 0.32]
        - [2021.01, 0.51]
        - [2022.19, 0.7]
        - [2023.37, 0.89]
        - [2024.54, 1.09]
        - [2025.72, 1.28]
        - [2026.9, 1.48]
        - [2028.08, 1.67]
    - label: "Orbit, crossing B"
      color: "#0F766E"
      style: line
      points:
        - [1991.47, 101.4]
        - [1992.65, 101.01]
        - [1993.82, 100.58]
        - [1995.0, 100.11]
        - [1996.17, 99.6]
        - [1997.35, 99.05]
        - [1998.52, 98.46]
        - [1999.7, 97.83]
        - [2000.87, 97.15]
        - [2002.05, 96.42]
        - [2003.22, 95.64]
        - [2004.4, 94.82]
        - [2005.57, 93.95]
        - [2006.75, 93.04]
        - [2007.92, 92.07]
        - [2009.1, 91.06]
        - [2010.27, 90.01]
        - [2011.44, 88.9]
        - [2012.62, 87.76]
        - [2013.79, 86.57]
        - [2014.97, 85.34]
        - [2016.14, 84.07]
        - [2017.31, 82.77]
        - [2018.49, 81.44]
        - [2019.66, 80.08]
        - [2020.83, 78.7]
        - [2022.01, 77.3]
        - [2023.18, 75.88]
        - [2024.35, 74.46]
        - [2025.52, 73.03]
        - [2026.7, 71.6]
        - [2027.87, 70.17]
evidence:
  - label: "TESS, crossing A"
    value: "best dip of the sector within 1.2 days in 6 of 6 sectors; chance about 4 in 10 million"
  - label: "MACHO, 1992 to 2000"
    value: "14 of 16 dim nights in two 6-day windows; at most 10 in 5,000 random draws"
  - label: "Outer period"
    value: "143.17 days (95%: 143.16 to 143.24)"
  - label: "Eccentricity and turn"
    value: "0.37 (0.36 to 0.70) and 2.1 degrees per year (0.9 to 2.7)"
  - label: "Next crossings"
    value: "about 22 to 24 January and 5 to 6 April 2027"
---

## Findings

**The main claim holds: TESS sees the crossings of a third star every 143 days, in the years before the entry's six events. The old MACHO light shows them too, back to 1992. The second crossing moves: its place in the cycle shifted by about 25 days in 30 years. So the outer orbit is stretched, and its long axis turns.**

We call the two crossings A (day 0 of the entry's 143.3-day cycle) and B (day 74).

### TESS finds the dips where they should be

We searched 41 usable TESS sectors (2018 to 2025) for dips of 0.35 to 2.4 days. The search did not know the 143.3 days.

- Six well-covered sectors contain a crossing A. In all six, the best dip of the sector lies within 1.2 days of it. For random times we expect this in about 9% of cases, so the chance of six out of six is about 4 in 10 million. A seventh sector starts just after a crossing and catches the end of a dip.
- At the entry's fixed time for B, only 1 of 7 sectors has its best dip. The reason is that B moves (see below).
- In 11 sectors, the best dip is deeper than 2 electrons per second, about 10% of the star's light. All 11 lie at A or on the moving track of B.
- These dips take away about 15 to 35% of the light at their lowest 3-hour point. Most last about a day or less.

The dips lie on this star. In 10 of 12 cases, the centre of the lost light is within 0.3 TESS pixels (6 arcsec).

### MACHO: outer eclipses in the 1990s

The entry lists one MACHO dip of December 1994 (0.43 mag) that does not fit its rhythm. It does fit, at the old place of B. MACHO has 16 dim nights between 1992 and 2000. Of these, 14 fall in two 6-day windows of the 143.3-day cycle, near day 141 (A) and day 99 (B). In 5,000 random draws of 16 nights, the best was 10.

### The outer orbit is stretched and turns

| Year | Place of B in the 143.3-day cycle |
|---|---|
| 1993 to 1996 | day 98 to 102 |
| 1998 to 1999 | day 97 to 99 |
| 2018 to 2021 | day 79 to 82 |
| 2023 to 2024 | day 74 |

A moved by only about 2.5 days in the same time. We fitted 32 crossings:

| Model | Misfit (−2 ln L) | BIC |
|---|---|---|
| Two fixed clocks | 149.5 | 166.8 |
| Stretched orbit that turns | 20.9 | 41.7 |
| The same, plus the motion of the inner pair | 2.7 | 33.9 |

| | Without inner pair (95%) | With inner pair (95%) |
|---|---|---|
| Outer period (days) | 143.17 (143.16 to 143.24) | 143.17 (143.16 to 143.18) |
| Eccentricity | 0.37 (0.36 to 0.70) | 0.37 (0.36 to 0.39) |
| Turn (degrees per year) | 2.1 (0.9 to 2.7) | 2.2 (1.8 to 2.4) |

A turn like this is expected in a tight triple. For a flat system with these periods, theory gives roughly 2.3 to 2.8 degrees per year if the third star has between all and half of the mass of the pair. The orbit should turn forwards, and the data prefer that: turning backwards is worse by 10 to 16 in −2 ln L, and needs an extreme orbit. So size and direction both fit three stars. This is a good argument for the entry's reading.

### The inner pair shows up in the times

A crossing comes early or late, depending on where the two inner stars are. We allowed a shift of up to K1 or K2 days that follows the 6.47-day clock. The fit gives 1.1 and 1.4 days. For equal stars we expect about 1.3. The phase was free, and it came out at 175 degrees, where geometry asks for 180 (or 0, if the two stars swap names).

This is a good sign, but not proof. Of 120 wrong inner periods, 6 improved the fit as much as the real one.

### The outer eclipses come and go

This table counts nights within 1.6 days of an expected crossing. Inner eclipses are left out for OGLE.

| Years | Survey | Dim nights at A and B | Far from crossings |
|---|---|---|---|
| 1992 to 2000 | MACHO | 14 of 43 | 1 of 904 |
| 2001 to 2016 | OGLE | 0 of 38 | 1 of 826 |
| 2022 to 2024 | OGLE | 10 of 21 | 2 of 354 |

So there were no, or far fewer, outer eclipses from 2001 to about 2015. The inner eclipses also come and go. They are clear in 2001 to 2005, weak or absent in 2005 to 2009, and clear again until 2015. Orbits that tilt would do both.

## Next crossings

| Crossing | Clock | Passages of the two inner stars |
|---|---|---|
| B | 22 January 2027 | about 22 and 24 January |
| A | 6 April 2027 | about 5 and 6 April |
| B | 14 June 2027 | about 14 and 15 June |
| A | 27 August 2027 | about 27 and 29 August |

The clock is uncertain by 1 to 1.5 days. The entry gives 25 January, so observers should start on 21 January. A is the safer target: TESS saw every A that it covered well, but it saw no B in November 2025.

## Controls

- **Empty places.** We ran the same dip search at 8 places around the star in each sector. Several of them have higher scores, because variable neighbours are close. So we rely on the times of the dips and not on their scores.
- **Other phases.** For 550 other start days of the 143.3-day cycle, at most 4 sectors matched.
- **Parts left out.** Without four of the TESS dips, or without all of TESS, the period, the eccentricity (0.35 to 0.41) and the turn (1.7 to 2.5 degrees per year) stay similar. Without MACHO, a turning orbit is still better, but its rate is not known.

## Limits

- We chose the MACHO windows after we saw the dips cluster there. The random draws take this into account, the orbit fit does not.
- Many MACHO crossings rest on one night.
- The long dip in TESS sector 88 (January 2025, about 3 to 4 days) is uncertain. Its light is lost 1.2 pixels from the star, and the blind search did not pick it. The orbit is the same without it.
- Some dips are not explained: MACHO in 1994 (day 112), Gaia on 11 May 2015, and two single OGLE values around December 2023 and January 2024.
- A star of magnitude 17.6 lies 4.4 arcsec away. TESS cannot separate it, but OGLE can, and it sees the same clock.
- We fitted only times. A full model of the light would give sizes and masses.
- An early version of our inner-pair clock used the catalog time and was wrong. We refitted it from the OGLE light: eclipses at JD 2456002.54 with 6.47045 days.

## Next steps

- Dense light around the dates above, best with several nights on each side.
- A full model of light and motion for three stars, which can use all crossings since 1992.
