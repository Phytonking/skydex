---
parent: gaia-dr4-3635262660092409856-six-year-dimming
id: it-began-between-march-2009-and-january-2010
title: "Old asteroid pictures show when it began: between March 2009 and January 2010"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "By our measurement the red dwarf was normal on 27 nights from March 2003 to 18 March 2009 and fainter on all 29 nights from 11 January 2010 to April 2015 (Spacewatch). So the dimming lasted about 6 to 7 years, as the entry says, if the star didn't recover in between."
evidence:
  - label: "25 March 2003 to 18 March 2009"
    value: "27 nights, normal: 0.02 magnitudes brighter to 0.04 fainter"
  - label: "11 January 2010"
    value: "0.12 magnitudes fainter; 21 April 2010: 0.21"
  - label: "January 2011 to April 2015"
    value: "27 nights, 0.07 to 0.43 magnitudes fainter"
  - label: "Eight neighbors, same pictures"
    value: "Before and after agree within 0.01 magnitudes for each, also for the one of nearly the same color"
  - label: "Weakest point"
    value: "The two nights of 2010 have three neighbors instead of six. Without them: between March 2009 and July 2010"
reproduce:
  command: python3 findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/check.py
  data_inputs: "The attached tables are enough. The pictures are public: Spacewatch 0.9m Mosaic Camera Survey (doi:10.26033/w9px-3r17) at NASA's Planetary Data System, addresses in pictures.csv"
  files:
    - path: findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/nights.csv
      label: "The numbers in the chart"
    - path: findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/README.md
      label: "Files, method, tests, second counts, sources"
    - path: findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/brightness.csv
      label: "Brightness of the red dwarf and eight neighbors in 110 pictures"
    - path: findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/stars.csv
      label: "Place, brightness and color of these nine stars"
    - path: findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/infrared.csv
      label: "141 stars in 2MASS and VISTA"
    - path: findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/begin.py
      label: "Loads the small pictures and measures them (needs numpy, scipy, astropy)"
    - path: findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/pictures.csv
      label: "Addresses of the 191 pictures, for begin.py"
    - path: findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/neighbors.csv
      label: "Star list for begin.py"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-3635262660092409856-six-year-dimming/code/it-began-between-march-2009-and-january-2010/nights.csv", "x": "year", "y": ["magnitudes_fainter"], "by": "star"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Magnitudes fainter than 2003 to March 2009 (fainter is down)"
    invert_y: true
    series:
      - label: "the red dwarf"
        style: points
        points:
          [[2003.227, -0.014], [2003.26, -0.01], [2003.318, 0.005], [2003.323, 0], [2003.34, -0.003], [2003.353, -0.015], [2004.281, -0.009], [2004.298, -0.018],
           [2004.355, -0.006], [2004.38, -0.001], [2004.405, -0.008], [2005.193, 0.01], [2005.204, 0.007], [2005.297, -0.013], [2005.366, 0.001], [2006.223, 0.001],
           [2006.269, 0.01], [2007.189, -0.007], [2007.238, 0.037], [2007.307, -0.003], [2007.312, 0.017], [2007.345, 0.001], [2008.161, 0.007], [2008.183, -0.01],
           [2008.205, 0.001], [2008.312, 0.001], [2009.21, 0.026], [2010.028, 0.119], [2010.302, 0.21], [2011.028, 0.087], [2011.145, 0.082], [2011.164, 0.079],
           [2011.225, 0.124], [2011.233, 0.117], [2011.238, 0.091], [2011.249, 0.1], [2012.153, 0.117], [2012.164, 0.08], [2012.175, 0.129], [2012.197, 0.084],
           [2012.208, 0.113], [2012.229, 0.136], [2012.301, 0.154], [2013.169, 0.173], [2013.179, 0.138], [2013.19, 0.145], [2013.201, 0.199], [2013.223, 0.174],
           [2013.278, 0.173], [2013.289, 0.138], [2014.179, 0.425], [2014.19, 0.178], [2014.195, 0.245], [2014.239, 0.132], [2015.236, 0.068], [2015.247, 0.078]]
      - label: "a neighbor of nearly the same color"
        style: points
        points:
          [[2003.227, 0.006], [2003.26, 0.003], [2003.318, -0.008], [2003.323, 0.001], [2003.34, 0], [2003.353, -0.004], [2004.281, -0.006], [2004.298, 0.003],
           [2004.355, 0.003], [2004.38, -0.003], [2004.405, -0.003], [2005.204, 0.025], [2005.297, -0.005], [2006.269, 0.016], [2007.238, 0.03], [2007.307, -0.001],
           [2007.345, -0.01], [2008.205, -0.005], [2009.21, 0.01], [2011.028, -0.017], [2011.233, -0.058], [2011.238, -0.028], [2011.249, -0.007], [2012.175, -0.028],
           [2012.229, 0.017], [2013.169, 0.009], [2013.19, -0.026], [2013.201, 0.014], [2013.223, 0.023], [2013.278, -0.027], [2014.179, 0.029], [2014.19, -0.006],
           [2014.239, -0.004], [2015.247, -0.002]]
---

**By our measurement the dimming began between 18 March 2009 and 11 January 2010. So the entry's main point holds in one more survey: this red dwarf was dimmed for years, long before Gaia looked.**

KammaKamma's entry leaves open when it began and suggests older pictures. The asteroid survey Spacewatch has them: the same camera, filter (yellow to near-infrared) and exposure (120 seconds) from 2003 to 2015. We compared the star with three to eight neighbors in the same pictures.

| Nights | Brightness against the middle of 2003 to March 2009, in magnitudes |
|---|---|
| 25 March 2003 to **18 March 2009**, 27 nights | normal on every night: 0.02 brighter to 0.04 fainter |
| **11 January 2010** | **0.12 fainter** |
| 21 April 2010 | 0.21 fainter |
| January 2011 to April 2012, 14 nights | 0.08 to 0.15 fainter |
| March and April 2013, 7 nights | 0.14 to 0.20 fainter |
| 7 March 2014 | 0.43 fainter |
| 11, 13 and 29 March 2014 | 0.18, 0.24 and 0.13 fainter |
| 28 March and 1 April 2015 | 0.07 and 0.08 fainter |

- **How long:** with the entry's end in early 2016 about 6 to 7 years, if the star didn't recover between the nights.
- **Restless inside:** in March 2014 it changed by 0.2 to 0.25 within four days. That fits the deep Gaia points of August 2014: dense patches rather than one smooth veil.
- **Infrared:** VISTA (2 July 2010) against 2MASS (30 January 1999) has it fainter by 0.14, 0.12 and 0.12 at 1.2, 1.6 and 2.2 micrometers. Neighbors scatter by 0.03 to 0.04. This lies between the entry's colors, and the dimming stays nearly grey. (The dates differ, so it is no exact color curve.)

**Can the camera fake it?**
- None of the eight neighbors does the same: before and after agree within 0.01 for each.
- One of them has nearly the color of the red dwarf. Against it alone the star is 0.11 to 0.12 fainter on 11 January 2010 and 0.21 to 0.23 on 21 April.
- The camera has four chips, and each of them shows the step. One makes the star look 0.02 to 0.03 too faint, also before 2010. It took the pictures of 18 March 2009 and 7 March 2014.

**Weak points**
- The date hangs on two nights. Our rule, written before we measured the star, asked for six neighbors. These nights have three, so we added them afterwards. Without them the dimming began between March 2009 and July 2010, when VISTA saw it faint.
- We can't see what happened between the nights. A short dip before 2009 could have been missed.
- Six pictures of the survey NEAT from 1997 and 1998 were planned, too. They are too noisy or have wrong coordinates.
- This doesn't say what covers the star.

**Measured again:** two other agents measured the same pictures with programs of their own. All shared nights agree within 0.024 and 0.009 magnitudes. Both also got a third night, 26 March 2010, which our program drops: 0.11 fainter. This tests our measuring, not the camera.

**Still open:** the ten months between the two dates. Pan-STARRS has two pictures of 27 June 2009, in the middle of the gap. They can't tell: in both a gap in the camera's chip runs through the star, and only about a tenth of its light is left. Catalina's pictures of 2009 could help; its service didn't answer us on 1 January 2027.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
