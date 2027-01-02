---
id: denis-j1454-6604-brown-dwarf-masses
name: "First masses for the two L dwarfs of DENIS J1454-6604, 35 light-years away"
short_description: "Gaia and Hubble weigh a nearby pair of dim objects: both sit near the border between star and brown dwarf"
claim: "DENIS J1454-6604AB is a close pair at about 10.8 pc whose companion was inferred from a wobble in 2014. Public Hubble images from December 2014 show both objects 0.38 arcsec apart, and Gaia DR4 lists them separately in 2017.5. Gaia's visits show that the brighter one curves by 9.0 mas per year squared, straight towards the fainter one. This alone puts the fainter one at about 53 Jupiter masses or more. An orbit fitted to both objects, with the ground-based motion of 2009 to 2013, gives 67 ± 6 and 63 (+3/-2) Jupiter masses and a period of about 26 years (22 to 31). We found no published image or mass of the pair."
claim_type: measurement
status: candidate
kind: brown dwarf binary with dynamical masses
uat:
- Brown dwarfs
- L dwarfs
- Visual binary stars
- Stellar masses
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 223.538999
  dec_deg: -66.081582
identifiers:
- DENIS J145407.8-660447
- Gaia DR4 5848753805085988352
- Gaia DR4 5848753805093944704
summary_rows:
- label: Mass of the brighter object
  value: 67 ± 6 Jupiter masses
  dim: 54 to 79 at 95%
- label: Mass of the fainter object
  value: 63 (+3/-2) Jupiter masses
  dim: 59 to 68 at 95%
- label: Period
  value: about 26 years
  dim: 20 to 40 at 95%; Gaia covers 5 years
- label: Separation
  value: 0.38 arcsec in 2015.0, 0.41 in 2017.5
  dim: Hubble and Gaia DR4
- label: Control
  value: Epsilon Indi Ba and Bb
  dim: same code gives 69.7 and 53.0; published 66.9 and 53.3
reproduce:
  files:
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/orbit_and_masses.csv
    label: Orbit and masses with ranges
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/hubble.csv
    label: Positions and brightness from Hubble
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/chart.csv
    label: The numbers in the chart
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/PROTOCOL.md
    label: Rules
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/archive_images.py
    label: Finds and downloads the Hubble images
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/hubble_fit.py
    label: Two-star fit of the Hubble images
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/aip.py
    label: Downloads the Gaia visits
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/orbit.py
    label: Reads the Gaia visits and orbit formulas
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/load_epochs.py
    label: Loads both objects
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/pull.py
    label: Curve of the bright object and its checks
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/orbit_fit.py
    label: Orbit and masses
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/ground_motion.py
    label: Test with the 2009 to 2013 motion, final ranges
  - path: findings/code/denis-j1454-6604-brown-dwarf-masses/control_eps_indi.py
    label: Control on Epsilon Indi B
  repo: null
  data_inputs: "Gaia DR4 epoch astrometry (Gaia@AIP); Hubble program 13724, visit ICP505 (MAST); proper motion from Dieterich et al. 2014"
credit:
  observed_by: "ESA Gaia / DPAC; NASA/ESA Hubble Space Telescope, program 13724 (PI Todd Henry)"
  measured_by: "Gaia DPAC (visits); Dieterich et al. 2014 (wobble, motion of 2009 to 2013)"
  found_by: "Dieterich et al. 2014 inferred the companion. Avi Agola (@Phytonking) with Claude Code (Anthropic) measured the images and the masses"
data:
  survey: Gaia and Hubble
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and NASA/ESA/STScI"
known_check:
  date: '2027-01-02'
  sources:
  - "SIMBAD: titles of the 18 papers linked to the object"
  - "arXiv and web searches for the object name with binary, orbit and mass"
  - "Dieterich et al. 2014 (arXiv:1312.1736) and Vrijmoet et al. 2020 (arXiv:2009.00121)"
  - "WDS, UltracoolSheet, all Gaia DR4 nss tables that we queried (acceleration, orbit, resolved pair, multiplicity), Skydex, GitHub code search"
  - "Not checked: ADS full text, theses and conference talks"
  result: "The companion was inferred in 2014. The Hubble target name is DEN1454-6604AB, so the program team knew of the pair and may have measured it. We found no published separation or mass."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/denis-j1454-6604-brown-dwarf-masses/chart.csv", "x": "year", "y": ["shift_mas"], "by": "group"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Shift from a straight path, towards the faint object (mas)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[2015.066, 29.38], [2015.066, 27.79], [2015.477, 18.83], [2015.64, 15.44], [2015.739, 13.85], [2015.926, 10.78], [2015.926, 10.11], [2015.927, 11.04],
           [2015.927, 10.43], [2016.102, 8.75], [2016.102, 7.76], [2016.192, 8.96], [2016.352, 5.13], [2016.352, 4.37], [2016.353, 5.35], [2016.353, 6.27],
           [2016.51, 3.94], [2016.51, 3.7], [2016.51, 3.71], [2016.511, 3.4], [2016.776, 2.06], [2016.776, 1.81], [2016.96, 1.89], [2016.96, -0.31],
           [2017.139, -0.01], [2017.139, 0.65], [2017.223, 0.65], [2017.357, 0.54], [2017.357, 1.53], [2017.357, 0.39], [2017.358, 0], [2017.358, 1.95],
           [2017.358, -0.01], [2017.389, 0.22], [2017.389, 0.04], [2017.39, -0.29], [2017.39, 0.52], [2017.39, 0.02], [2017.391, -0.3], [2017.391, 0.16],
           [2017.543, -1.35], [2017.543, 1.24], [2017.812, 0.01], [2017.812, -0.51], [2017.995, 1.2], [2018.254, 2.33], [2018.254, 2.36], [2018.405, 3.46],
           [2018.406, 4.54], [2018.406, 4.21], [2018.406, 4.11], [2018.406, 3.87], [2018.438, 4.95], [2018.438, 4.28], [2018.438, 6.07], [2018.439, 5.01],
           [2018.439, 5.41], [2018.576, 5.72], [2018.847, 8.38], [2018.848, 8.64], [2018.848, 9.44], [2018.869, 8.96], [2018.869, 8.12], [2019.03, 10.71],
           [2019.03, 10.7], [2019.286, 14.2], [2019.442, 16.82], [2019.442, 17.25], [2019.443, 17.4], [2019.443, 17.17], [2019.444, 16.29], [2019.799, 23.73],
           [2019.799, 23.45], [2019.799, 23.72], [2019.949, 25.73], [2019.949, 26.59], [2019.949, 25.61], [2019.949, 26.02]]
      - label: "Steady pull, 9.0 mas per year squared"
        style: points
        points:
          [[2015, 28.07], [2015.125, 25.34], [2015.25, 22.74], [2015.375, 20.28], [2015.5, 17.97], [2015.625, 15.79], [2015.75, 13.76], [2015.875, 11.86],
           [2016, 10.11], [2016.125, 8.49], [2016.25, 7.02], [2016.375, 5.68], [2016.5, 4.49], [2016.625, 3.44], [2016.75, 2.53], [2016.875, 1.75],
           [2017, 1.12], [2017.125, 0.63], [2017.25, 0.28], [2017.375, 0.07], [2017.5, 0], [2017.625, 0.07], [2017.75, 0.28], [2017.875, 0.63],
           [2018, 1.12], [2018.125, 1.75], [2018.25, 2.53], [2018.375, 3.44], [2018.5, 4.49], [2018.625, 5.68], [2018.75, 7.02], [2018.875, 8.49],
           [2019, 10.11], [2019.125, 11.86], [2019.25, 13.76], [2019.375, 15.79], [2019.5, 17.97], [2019.625, 20.28], [2019.75, 22.74], [2019.875, 25.34],
           [2020, 28.07]]
---

## Plain-language summary
Brown dwarfs are objects too light to burn hydrogen like a star. The border lies near 75 times the mass of Jupiter. To find the mass of such an object, something must orbit it. In 2014 astronomers saw the dim dwarf DENIS J1454-6604 wobble and inferred a hidden partner. We found Hubble pictures that show the partner and used Gaia to follow both objects. Each has about 65 times the mass of Jupiter, so both are probably brown dwarfs.

## Methods and results

**Hubble.** In five images from 29 December 2014 a second point lies 0.38 arcsec away at position angle 134 degrees. The five filters agree within about 10 mas. The brighter object moves 0.6 arcsec per year, so a background star would have been left behind by 2017.5. Gaia DR4 then has the fainter object at 0.41 arcsec and 122 degrees, which fits an orbit. It is 2.2 magnitudes fainter in F845M and 3.9 fainter in F763M, so it is the cooler one.

**The pull.** A straight path misses Gaia's positions of the brighter object by 6.7 mas. A steadily curving path misses by 0.75 mas (chart). The curve points to position angle 121.8 ± 1.4 degrees, and the fainter object lies at 121.7. With the distance, the pull gives at least about 53 Jupiter masses for the fainter object. All visits used but one have the two at least 0.2 arcsec apart along the scan, so mixed light does not explain the curve.

**The orbit.** We fitted 93 visits of the brighter object, 18 of the fainter one and the F845M, F763M, F555W and F689M positions from Hubble. That fit alone allows periods of 12 to 45 years at 95%. It also predicts the motion of the light centre in 2009 to 2013. The value measured from the ground then (Dieterich et al. 2014), corrected for the mean motion of field stars, falls inside the prediction. Adding it narrows the result:

| Quantity | Gaia and Hubble | With the ground-based motion |
| --- | --- | --- |
| Mass of the brighter object (Jupiter masses) | 73 (65 to 94) | 67 (60 to 73) |
| Mass of the fainter object (Jupiter masses) | 65 (61 to 86) | 63 (61 to 66) |
| Period (years) | 19 (14 to 29) | 26 (22 to 31) |
| Semi-major axis (au) | 3.7 (3.2 to 4.8) | 4.3 (3.9 to 4.9) |
| Eccentricity | 0.41 (0.23 to 0.74) | 0.25 (0.20 to 0.31) |

Values are medians with 68% ranges.

**Control.** The same method on the Gaia visits of Epsilon Indi Ba and Bb gives 69.7 ± 1.2 and 53.0 ± 0.5 Jupiter masses and 11.3 years. Chen et al. (2022, arXiv:2205.08077) found 66.9 and 53.3 from ten years of images.

## Limitations
- Gaia covers only about a fifth of the orbit. The masses will shift as the orbit is filled in.
- The ranges leave out systematic errors of a few percent. In the control, one mass is off by 4%. Our parallax is 92.4 mas and the DR4 catalogue has 93.4, which changes the masses by about 3%.
- Gaia flags the fainter object's astrometry as unreliable. Many of its visits are in fact measurements of the brighter object, and we removed those by their position.
- The error of 6 mas per year for the ground-based motion is our choice.
- The brighter object could still be a star of very low mass.

## What would settle it
One new image with Hubble or adaptive optics. For the start of 2027 the fit puts the fainter object about 0.23 arcsec (0.20 to 0.25) almost due north of the brighter one. In 2017.5 it was to the south-east.
