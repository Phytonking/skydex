---
id: lawd-37-two-passes-2029
name: LAWD 37 will pass between two faint stars in 2029
short_description: "Hubble and Webb images show two stars, too faint for Gaia, that the nearby white dwarf will pass in May and July 2029"
claim: "The nearby white dwarf LAWD 37 will pass two faint stars in 2029: star A at 0.149 arcsec (68% range 0.139 to 0.158) around 19 May, and star B at 0.071 arcsec (0.057 to 0.086) around 12 July. For a mass of 0.56 Suns its gravity should move their images by about 6.3 and 11.9 milliarcseconds at closest approach. The stars are 10 and 11 magnitudes fainter than the white dwarf, so the useful measurements are probably those made months before and after."
claim_type: prediction
kind: predicted-microlensing-event
uat:
- Astrometric microlensing effect
- White dwarf stars
- Proper motions
- Ephemerides
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/lawd-37-two-passes-2029/path.webp
  fov_arcsec: 30
  survey: auto
coords:
  ra_deg: 176.479895
  dec_deg: -64.844333
  epoch_mjd: 58797.0
identifiers:
- LAWD 37
- WD 1142-645
- Gaia DR4 5332606522595645952
summary_rows:
- label: Star A, closest
  value: 19 May 2029 (+- 2 days), 0.149 arcsec
  dim: image shift about 6.3 mas; i = 21.3
- label: Star B, closest
  value: 12 July 2029 (+- 3 days), 0.071 arcsec
  dim: image shift about 11.9 mas; i = 22.4
- label: Shift still 1.0 mas at 1 arcsec
  value: A from Nov 2028 to Sep 2029, B from Jan to Oct 2029
  dim: for 0.56 Suns
- label: Event already observed, 2019
  value: 0.380 arcsec, shift about 2.8 mas
  dim: used by Hubble to weigh this white dwarf
reproduce:
  command: python3 findings/code/lawd-37-two-passes-2029/predict.py
  files:
  - path: findings/code/lawd-37-two-passes-2029/chart.csv
    label: The numbers in the chart
  - path: findings/code/lawd-37-two-passes-2029/predict.py
    label: The prediction, the 2019 test and the chart numbers
  - path: findings/code/lawd-37-two-passes-2029/positions.json
    label: Positions of both stars in seven Hubble visits and one Webb image
  - path: findings/code/lawd-37-two-passes-2029/measure_hubble.py
    label: How they were measured from the Hubble images
  - path: findings/code/lawd-37-two-passes-2029/measure_webb.py
    label: How they were measured from the Webb image
  - path: findings/code/lawd-37-two-passes-2029/planted_pairs.py
    label: Fake star pairs planted in the Webb image to find the error
  - path: findings/code/lawd-37-two-passes-2029/gaia_field.csv
    label: Gaia DR4 stars used as the reference frame
  - path: findings/code/lawd-37-two-passes-2029/lawd37.csv
    label: Gaia DR4 motion and parallax of LAWD 37
  - path: findings/code/lawd-37-two-passes-2029/figure.py
    label: Draws the picture
  repo: null
  data_inputs: Hubble WFC3/UVIS F814W images, programs 15705, 15961 and 16251 (MAST); Webb MIRI F770W image, program 7564 (MAST); Gaia DR4; NOIRLab Source Catalog DR2
credit:
  observed_by: NASA/ESA Hubble Space Telescope (programs 15705, 15961, 16251); NASA/ESA/CSA James Webb Space Telescope (program 7564); ESA Gaia / DPAC; DECam via the NOIRLab Source Catalog
  measured_by: Gaia DPAC (reference stars and LAWD 37); star positions measured for this entry
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. The Hubble images were taken by others for the 2019 event (McGill et al. 2023), and the Webb image by program 7564."
data:
  survey: HST; JWST; Gaia; NOIRLab Source Catalog
  release: Gaia DR4; NSC DR2; MAST public images
  usage_rules: Public archive data; credit NASA/ESA/CSA/STScI, ESA/Gaia/DPAC and NOIRLab
known_check:
  date: '2027-01-01'
  sources:
  - "Gaia DR4, 1.2 arcsec around both stars"
  - "Zenodo 25228243 (725 events, 2027-2045, compared there with 17 published lists)"
  - "Bramich & Nielsen 2018 almanac and McGill et al. 2023, text"
  - "Skydex: Alpha Centauri passes entry and its table of 953 other passes"
  - GitHub code search, Zenodo, arXiv and web search for LAWD 37
  result: "No earlier prediction of these two passes was found. Many later events of LAWD 37 are published, but those lists use background stars seen by Gaia, and neither star is in Gaia DR4."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/lawd-37-two-passes-2029/chart.csv", "x": "year", "line": ["star_A", "star_B"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Distance from LAWD 37 (mas)"
    series:
      - label: "star A"
        style: line
        points:
          [[2028.701, 1640], [2028.778, 1337], [2028.789, 1293], [2028.799, 1250], [2028.832, 1124], [2028.854, 1042], [2028.887, 924], [2028.909, 850],
           [2028.92, 815], [2028.942, 748], [2028.953, 716], [2028.964, 685], [2028.986, 628], [2029.018, 554], [2029.04, 511], [2029.062, 474],
           [2029.073, 457], [2029.095, 427], [2029.128, 389], [2029.15, 367], [2029.238, 284], [2029.303, 210], [2029.336, 174], [2029.347, 164],
           [2029.358, 156], [2029.369, 150], [2029.38, 148], [2029.391, 150], [2029.402, 157], [2029.413, 168], [2029.424, 182], [2029.435, 201],
           [2029.446, 222], [2029.457, 246], [2029.489, 329], [2029.511, 392], [2029.533, 460], [2029.566, 569], [2029.588, 645], [2029.61, 724],
           [2029.654, 888], [2029.676, 972], [2029.687, 1015], [2029.697, 1057], [2029.774, 1356], [2029.796, 1440], [2029.84, 1603], [2029.873, 1720],
           [2029.895, 1795], [2029.906, 1831], [2029.916, 1866], [2029.927, 1901], [2029.949, 1968], [2029.971, 2032], [2029.993, 2091]]
      - label: "star B"
        style: line
        points:
          [[2028.701, 2102], [2028.789, 1756], [2028.799, 1713], [2028.81, 1670], [2028.843, 1545], [2028.876, 1426], [2028.898, 1350], [2028.92, 1278],
           [2028.942, 1210], [2028.975, 1117], [2028.997, 1060], [2029.018, 1009], [2029.04, 961], [2029.051, 939], [2029.084, 879], [2029.128, 810],
           [2029.238, 659], [2029.281, 593], [2029.303, 557], [2029.325, 518], [2029.369, 432], [2029.391, 384], [2029.435, 280], [2029.457, 224],
           [2029.478, 167], [2029.5, 112], [2029.511, 89], [2029.522, 74], [2029.533, 73], [2029.544, 87], [2029.555, 112], [2029.566, 142],
           [2029.599, 247], [2029.621, 323], [2029.654, 441], [2029.687, 563], [2029.697, 604], [2029.708, 646], [2029.796, 977], [2029.829, 1098],
           [2029.862, 1215], [2029.884, 1290], [2029.906, 1362], [2029.916, 1398], [2029.949, 1499], [2029.971, 1562], [2029.993, 1621]]
---

## Plain-language summary
LAWD 37 is a dead star only 15 light-years away, and it crosses the sky quickly. In the summer of 2029 it will slip between two very faint stars. Its gravity will bend their light a little, which gives a new chance to weigh it.

## Introduction
When one star passes in front of another, the nearer star's gravity shifts the image of the farther one. The size of the shift gives the nearer star's mass. Hubble did this with LAWD 37 in 2019 and found [0.56 +- 0.08 Suns](https://arxiv.org/abs/2206.01814). Lists of future passes rely on stars that Gaia can see, so they miss passes of fainter stars.

## Methods
- We followed 9,853 fast white dwarfs to 2040 and looked for faint stars on their paths in the NOIRLab Source Catalog. This was the strongest case.
- From the ground the target looked like one star. Hubble images from 2019-2020 show two, 0.41 arcsec apart.
- We measured both in seven Hubble visits and in a [Webb](https://www.stsci.edu/jwst/science-execution/program-information?id=7564) image from July 2025, using 32 to 110 Gaia stars per image as reference. We then carried their motion forward to 2029. The path of LAWD 37 includes its parallax.
- For Webb, we planted 300 fake pairs in the image to find the real error: 6 mas for star A and 15 mas for star B.

## Results

| | Star A | Star B |
|---|---|---|
| Brightness (i) | 21.3 | 22.4 |
| Closest approach | 19 May 2029 (17 to 21 May) | 12 July 2029 (10 to 15 July) |
| Distance then | 0.149 arcsec (0.139 to 0.158) | 0.071 arcsec (0.057 to 0.086) |
| Image shift then | 6.3 mas (6.0 to 6.8) | 11.9 mas (10.2 to 13.9) |
| Within 1 arcsec | 13 Nov 2028 to 6 Sep 2029 | 9 Jan to 20 Oct 2029 |

- **Test on the 2019 event:** the same code gives 12 November 2019 at 0.399 arcsec. The published prediction was 11 November (+- 4 days) at 0.380 (+- 0.010).
- **Test of stability:** leaving out any one image keeps star A between 0.142 and 0.151 arcsec and star B between 0.061 and 0.081. Hubble alone gave 0.142 and 0.080.

## Discussion
- **Hard to observe at closest approach.** LAWD 37 is about 10 magnitudes brighter than star A, and the 2019 star was about 7 fainter. At 1 arcsec the shift is still about 1 mas, and the glare is weaker. Infrared may help, because the white dwarf is blue. We did not test whether any telescope could do it.
- **The stars' own motion is the main uncertainty.** A second Webb image from July 2026 exists but is not public yet. It should tighten the dates and distances above.
- **Not included:** small errors in Hubble positions of faint stars from detector damage, beyond the corrections already applied to the images.
- In the picture, the stars are shown where they were in November 2019.
- Claude Code (Anthropic) did this analysis, and no astronomer has checked it.
