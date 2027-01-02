---
parent: cfht-d4tnol
id: light-on-the-orbit-2021-2022
title: "A light on D4TNOL's path in 2021 and 2022: the place fits, the brightness doesn't, so we can't tell"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-02"
summary: "In public pictures of 28 September 2021 and 23 August 2022 a light stands and moves as Danielius Stasiulis's D4TNOL should. But it is about half a magnitude too faint and misses the brightness rule we had fixed before. So by our rule we can't tell whether it is D4TNOL."
evidence:
  - label: "Light on both nights"
    value: "Signal 20.3 in 89 added exposures (2021) and 11.4 in 58 (2022)"
  - label: "Brightness, the mark it missed"
    value: "25.45 and 25.54 in the wide VR filter. Our rule asked for 24.0 to 25.3. Expected were about 24.9"
  - label: "One orbit for all"
    value: "26 positions, 2005-06-08 to 2022-08-23, chi-squared 42.3 for 46 degrees of freedom"
  - label: "Orbit, if the light is D4TNOL"
    value: "a 46.203 ± 0.002 au (your positions alone: 46.21 ± 0.09), e 0.1862, i 7.556°, around the center of mass of the solar system"
  - label: "Test with a known answer"
    value: "29 of 30 invented bodies found, no false pair on 180 strips moved to empty sky. The first exam had failed (21 of 30, 24 needed), and the program was repaired once"
  - label: "Second test, on four other nights"
    value: "Not carried out. Its exam failed (12 of 30 invented bodies passed, 24 needed), so we didn't look at the real place"
images:
  figure: findings/followups/cfht-d4tnol/assets/light-on-the-orbit-2021-2022/d4tnol.png
  figure_caption: "The light on 28 September 2021 and 23 August 2022. Each square is the sum of one night along the path of D4TNOL. In the gray corner a star was left out"
reproduce:
  command: python3 findings/followups/cfht-d4tnol/code/light-on-the-orbit-2021-2022/seen.py findings/followups/cfht-d4tnol/code/light-on-the-orbit-2021-2022/pictures-d4tnol.csv 2021
  data_inputs: "20 public exposures of one night (about 100 MB) from NOIRLab's Astro Data Archive. The program loads them (needs numpy, scipy, astropy). The orbit: python3 findings/followups/cfht-d4tnol/code/light-on-the-orbit-2021-2022/join.py findings/code/cfht-d4tnol/astrometry.psv findings/followups/cfht-d4tnol/code/light-on-the-orbit-2021-2022/d4tnol-2021-2022.psv (needs numpy, astropy, jplephem, naif-de440)"
  files:
    - path: findings/followups/cfht-d4tnol/code/light-on-the-orbit-2021-2022/seen.py
      label: "Adds 20 exposures along the path and, as a test, along the same path backwards"
    - path: findings/followups/cfht-d4tnol/code/light-on-the-orbit-2021-2022/pictures-d4tnol.csv
      label: "The exposures and the calculated places"
    - path: findings/followups/cfht-d4tnol/code/light-on-the-orbit-2021-2022/join.py
      label: "Fits one orbit to two position files"
    - path: findings/followups/cfht-d4tnol/code/light-on-the-orbit-2021-2022/d4tnol-2021-2022.psv
      label: "Our two positions"
---

**Danielius Stasiulis found D4TNOL in pictures of 2005 and 2006. In public pictures of 2021 and 2022 a light stands and moves as it should, but it is too faint for the rule we had fixed before. So by our rule we can't tell.** One new deep picture at the place given below would settle it. A measurement of your own in the same pictures would help, too.

![Two squares of sky, each the sum of one night along the path of the body. In the middle of both stands a round dark spot.](findings/followups/cfht-d4tnol/assets/light-on-the-orbit-2021-2022/d4tnol.png)

| Time of the place (UTC) | Exposures added | RA | Dec | Signal | Brightness (VR) |
|---|--:|--:|--:|--:|--:|
| 2021-09-28 02:07 | 89 of 2 minutes | 354.444663 | -6.367797 | 20.3 | 25.45 |
| 2022-08-23 07:40 | 58 of 2 minutes | 356.367089 | -5.368488 | 11.4 | 25.54 |

Each position is good to about 0.11 arcseconds (J2000, seen from the telescope). Signal is the light divided by its noise.

**The place speaks for it**

- Your orbit is good to more than 200 arcseconds along the path and 0.8 across. The lights stand 11 and 13 from the calculated places, along the path.
- Your 24 positions and the light of 2021 give the place in 2022 to 0.24 arcseconds. The light stands 0.13 from it.
- Leftover spots pair up like this less than once in 1,000 looks, another body beyond Neptune less than once in a million. We counted this after the look, so it can't replace the rule.

**The brightness speaks against it**

- Your r values have a mean of 24.7. D4TNOL is about 2 au farther away now, so one expects about 24.9. The light is half a magnitude fainter, and our rule ended at 25.3.
- Your magnitudes may be 0.1 to 0.3 off, as you write, ours 0.2 to 0.3, and a body can turn a darker side to us.

**What you gain if it is D4TNOL**

| | Your 24 positions | With the two new ones |
|---|--:|--:|
| Average distance a (1 au = Earth to Sun) | 46.21 ± 0.09 | 46.203 ± 0.002 |
| How oval, e | 0.186 ± 0.004 | 0.18618 ± 0.00003 |
| Tilt i | 7.5562° ± 0.0004° | 7.55626° ± 0.00004° |
| Place on 1 October 2027, 0:00 UTC | good to 383 arcseconds | RA 1.76986, Dec -2.08517, good to 0.8 arcseconds |

**How we tested the method**

- The first exam failed: 21 of 30 invented bodies found, 24 needed, and too many false spots. We repaired the program once and raised the mark for a spot. It then found 29 of 30 new ones, and we looked once.
- A second test on four other nights failed its exam (12 of 30), so we never looked for D4TNOL there.
- The same search [found your D4TNOD](https://skydex.org/cfht-d4tnod), with more about the method.

All new pictures come from one camera. We sent nothing to the Minor Planet Center. The find is yours, and so is the report.

**Data:** This project used data obtained with the Dark Energy Camera (DECam), which was constructed by the Dark Energy Survey (DES) collaboration, on the Víctor M. Blanco telescope at Cerro Tololo Inter-American Observatory, NSF NOIRLab. Survey DEEP, program 2019A-0337 (PI: Trilling), from NOIRLab's Astro Data Archive. Pictures: CTIO/NOIRLab/DOE/NSF/AURA, added and cut by us. Stars for the lining up: Gaia, ESA. Orbit fits: the planets' places from JPL's DE440, and a second program with those of astropy; both give the same.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
