---
id: ec-19249-7343-white-dwarf-19-parsecs
name: "The companion of the red dwarf EC 19249-7343, 63 light-years away, is a white dwarf"
short_description: "Gaia weighs the dim companion of a nearby red dwarf: too heavy for its light, so it is a white dwarf"
claim: "EC 19249-7343 is a red dwarf at 19.4 pc with a companion 0.7 arcsec away. Gaia DR4 visits show the red dwarf curving by 3.46 ± 0.04 mas per year squared, straight towards the companion. That requires at least 0.34 solar masses. An orbit with published speckle positions gives 0.66 (0.51 to 0.99). A red dwarf as faint as the companion would have about 0.14, and the 20-parsec census of 2024 assumed 0.10. The companion is also far too blue for a red dwarf. Together this points to a white dwarf, which earlier work had named as one of two options."
claim_type: confirmation
status: candidate
kind: white dwarf companion of a red dwarf
uat:
- White dwarf stars
- Low mass stars
- Visual binary stars
- Solar neighborhood
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 292.7599
  dec_deg: -73.6189
identifiers:
- EC 19249-7343
- WDS 19310-7337
- Gaia DR4 6415630939116638464
- Gaia DR4 6415630939119055872
summary_rows:
- label: Lowest possible mass of the companion
  value: 0.34 solar masses
  dim: from the pull on the red dwarf and the distance alone
- label: Mass from the orbit
  value: 0.66 (0.51 to 0.99) solar masses
  dim: 68% range; above 0.41 at 97.5%
- label: Mass of a red dwarf this faint
  value: about 0.14 solar masses
  dim: absolute G 12.5
- label: Distance
  value: 19.4 pc
  dim: Gaia DR4
- label: Comparison
  value: 141 other close pairs
  dim: none exceeds the expected mass by more than a factor 1.7; this one by 2.4
reproduce:
  files:
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/pulls.csv
    label: Pull and minimum mass for 142 close pairs
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/chart.csv
    label: The numbers in the chart
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/PROTOCOL.md
    label: Rules, with later changes
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/pairs.py
    label: Finds close pairs
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/download.py
    label: Downloads the Gaia visits
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/aip.py
    label: Reads the archive
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/orbit.py
    label: Reads the Gaia visits and orbit formulas
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/pull.py
    label: Measures the pull on each star
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/mass_against_light.py
    label: Compares mass and brightness
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/orbit_fit.py
    label: Orbit of EC 19249-7343
  - path: findings/code/ec-19249-7343-white-dwarf-19-parsecs/final_numbers.py
    label: Final numbers and chart
  repo: null
  data_inputs: "Gaia DR4 epoch astrometry (Gaia@AIP); speckle positions of Vrijmoet et al. 2022; WDS; SkyMapper DR4"
credit:
  observed_by: "ESA Gaia / DPAC; SOAR speckle program (Vrijmoet et al. 2022); SkyMapper"
  measured_by: "Gaia DPAC (visits); Vrijmoet et al. 2022 (separation in 2019 and 2020)"
  found_by: "Merc et al. 2021 suggested a white dwarf or a second red dwarf; Vrijmoet et al. 2022 resolved the pair. Avi Agola (@Phytonking) with Claude Code (Anthropic) measured the mass"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "SIMBAD and the titles of its 14 linked papers; WDS; GitHub code search; arXiv and web searches by name"
  - "Merc et al. 2021 (arXiv:2107.05953), Vrijmoet et al. 2022 (arXiv:2202.04688), Kirkpatrick et al. 2024 (arXiv:2312.03639, table 4)"
  - "Recent paper on hidden white dwarfs within 20 pc (arXiv:2607.11320); Skydex, including hidden-white-dwarfs-within-40-parsecs"
  - "Added after publication: exopo.st (Thompson et al. 2026, arXiv:2611.12841, with its Gaia DR4 sets) and OpenOrbit v2.4 (arXiv:2612.30798)"
  - "Not checked: ADS full text and the white dwarf lists by position"
  result: "The pair is known and a white dwarf was suggested in 2021, next to a second option of two red dwarfs. The 2024 census repeats both options and adopts types M3.5 and M6.5 with 0.295 and 0.102 solar masses. We found no mass measurement in papers. The automatic fits of exopo.st from December 2026 do give one (see the correction). OpenOrbit has no orbit for the star."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/ec-19249-7343-white-dwarf-19-parsecs/chart.csv", "x": "companion_abs_G", "y": ["minimum_mass_Msun"], "by": "group"}
    mode: "scatter"
    x_label: "Absolute G of the companion (fainter to the right)"
    y_label: "Lowest mass from the pull (solar masses)"
    series:
      - label: "EC 19249-7343"
        style: points
        points:
          [[12.48, 0.337]]
      - label: "Other close pairs"
        style: points
        points:
          [[8.58, 0.528], [8.6, 0.453], [8.63, 0.346], [8.78, 0.195], [9.25, 0.419], [9.32, 0.541], [9.36, 0.22], [9.39, 0.419],
           [9.4, 0.438], [9.63, 0.361], [9.64, 0.634], [9.71, 0.269], [9.72, 0.288], [9.75, 0.389], [9.8, 0.277], [9.81, 0.262],
           [9.84, 0.379], [9.86, 0.176], [9.87, 0.23], [9.89, 0.102], [9.9, 0.259], [9.98, 0.261], [9.98, 0.295], [9.99, 0.251],
           [10.01, 0.089], [10.01, 0.197], [10.09, 0.278], [10.21, 0.31], [10.23, 0.122], [10.23, 0.293], [10.29, 0.345], [10.3, 0.191],
           [10.31, 0.374], [10.36, 0.23], [10.36, 0.322], [10.4, 0.213], [10.46, 0.238], [10.49, 0.121], [10.54, 0.227], [10.55, 0.264],
           [10.56, 0.295], [10.57, 0.249], [10.57, 0.257], [10.59, 0.162], [10.6, 0.198], [10.6, 0.515], [10.61, 0.099], [10.62, 0.187],
           [10.65, 0.189], [10.65, 0.279], [10.67, 0.151], [10.68, 0.21], [10.72, 0.223], [10.74, 0.255], [10.75, 0.211], [10.75, 0.213],
           [10.77, 0.113], [10.8, 0.074], [10.81, 0.228], [10.84, 0.114], [10.88, 0.204], [10.88, 0.266], [10.92, 0.24], [10.92, 0.285],
           [10.93, 0.193], [10.95, 0.134], [10.99, 0.295], [11.01, 0.139], [11.02, 0.174], [11.05, 0.145], [11.17, 0.146], [11.21, 0.177],
           [11.22, 0.221], [11.26, 0.239], [11.27, 0.214], [11.28, 0.187], [11.29, 0.152], [11.33, 0.143], [11.37, 0.183], [11.43, 0.2],
           [11.44, 0.144], [11.44, 0.247], [11.44, 0.248], [11.53, 0.137], [11.62, 0.106], [11.64, 0.198], [11.68, 0.195], [11.71, 0.239],
           [11.72, 0.138], [11.72, 0.17], [11.76, 0.204], [11.81, 0.139], [11.82, 0.212], [11.83, 0.193], [11.91, 0.145], [11.93, 0.131],
           [11.95, 0.074], [11.97, 0.094], [11.97, 0.144], [12, 0.14], [12.04, 0.154], [12.08, 0.018], [12.1, 0.162], [12.12, 0.118],
           [12.18, 0.123], [12.19, 0.079], [12.21, 0.101], [12.22, 0.122], [12.22, 0.15], [12.24, 0.121], [12.25, 0.157], [12.29, 0.096],
           [12.38, 0.115], [12.39, 0.132], [12.4, 0.153], [12.48, 0.078], [12.48, 0.151], [12.49, 0.155], [12.6, 0.134], [12.61, 0.161],
           [12.74, 0.086], [12.75, 0.136], [12.8, 0.12], [12.94, 0.015], [13.18, 0.101], [13.31, 0.116], [13.45, 0.116], [13.66, 0.061],
           [13.67, 0.059], [14.03, 0.089], [14.17, 0.093], [14.51, 0.094], [14.65, 0.053], [14.74, 0.079], [14.97, 0.076], [15.04, 0.023],
           [15.36, 0.077], [16.4, 0.056], [20.34, 0.048], [20.47, 0.003], [21.81, 0.039]]
      - label: "Mass expected for a red dwarf"
        style: points
        points:
          [[7.3, 0.64], [8.2, 0.57], [8.9, 0.49], [9.5, 0.41], [10.5, 0.32], [11.2, 0.23], [11.9, 0.165], [12.4, 0.145],
           [13.3, 0.12], [14.4, 0.1], [15.2, 0.089]]
---

## Plain-language summary
A white dwarf is the burnt-out core of a star like the Sun. Many near the Sun are known, but one that sits next to a brighter star is easily missed. EC 19249-7343 is a red dwarf 63 light-years away with a dim companion. Astronomers could not tell whether that companion was a white dwarf or a second red dwarf. We used Gaia to weigh it. It is several times too heavy to be a red dwarf that dim, so it is a white dwarf.

## How we found it
We measured how strongly each star in a close pair is pulled by the other, for pairs within about 75 pc. The pull gives a lowest possible mass for the companion. In 141 pairs that mass stays near or below what the companion's brightness suggests (chart). EC 19249-7343 stands out: at least 0.34 solar masses for an object as faint as a red dwarf of 0.14.

## Evidence

**The pull.** A straight path misses Gaia's positions of the red dwarf by 2.5 mas, a curved path by 0.25 mas. The curve points to within 0.6 ± 0.8 degrees of the companion. That direction was not put in.

**The orbit.** We fitted 95 visits of the red dwarf and 20 of the companion. That fit alone predicts where telescopes saw the companion later:

| Year | Predicted from Gaia | Observed |
| --- | --- | --- |
| 2019.54 | 0.662 arcsec, 176.1 degrees | 0.670 arcsec, 175.4 degrees |
| 2020.77 | 0.619 arcsec, 169.2 degrees | 0.630 arcsec, 169.1 degrees |
| 2025 | 0.49 arcsec, 133 degrees | 0.5 arcsec, 136 degrees (WDS, rounded) |

With the first two added, the companion has 0.66 (0.51 to 0.99) solar masses, the red dwarf 0.33 (0.18 to 0.55) and the period is about 70 years (48 to 100). Brightness suggests 0.3 for the red dwarf, which agrees.

**The colour.** The companion is 1.8 magnitudes fainter than the red dwarf in Gaia's G band, but 3.5 fainter in the redder I band (Vrijmoet et al. 2022). A fainter red dwarf would be redder, so the difference would shrink in I. SkyMapper finds the system at magnitude 13.95 in the ultraviolet u band, nearly as bright as the companion is in G (13.91). Red dwarfs give very little light there.

**Other explanations.** Two equal red dwarfs with the same total light would have about 0.24 solar masses, below the lowest possible mass. Three would reach 0.34, just enough for the lowest mass, but below the mass from the orbit and far too red. A normal star of 0.5 solar masses would be far brighter.

## Correction, 2 January 2027
We should have named an earlier mass. The website exopo.st fits Gaia data by machine, and its sets from December 2026 already gave this companion 0.39 (4 December) and 0.61 (22 December) solar masses. A third set gave a much higher value together with a much lighter red dwarf. The site does not say what kind of star the companion is. Our 0.66 (0.51 to 0.99) also uses the positions from telescopes.

## Limitations
- The orbit is only about 7% covered by Gaia, so the mass from the orbit is uncertain. The lowest mass does not depend on the orbit.
- The masses expected from brightness are good to about 20%. The pull exceeds them by a factor of 2.4.
- There is no spectrum of the companion alone. Merc et al. saw no broad hydrogen lines, which would fit a white dwarf without visible hydrogen.
- Two other pairs in the chart lie well above the expected mass: Gaia DR4 4149029568693276416 (1.7 times) and G 122-60 (1.6 times). They may have hidden third members. We have not studied them yet.

## What would settle it
An ultraviolet or blue spectrum with Hubble, which can separate the two stars.
