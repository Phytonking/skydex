---
id: j1508-3733-radio-fading
name: "SDSS J150855.09+373329.7"
short_description: "The centre of a nearby galaxy has faded in radio since 1987. A black hole may have torn a star apart there."
claim: "Candidate decades-old radio transient in the nucleus of the post-starburst galaxy SDSS J150855.09+373329.7 (z = 0.029). It gave 39 ± 5 mJy at 4.85 GHz in 1986-1987 (GB6) and 14.7 mJy at 1.4 GHz in July 1994 (FIRST), but only about 1.35 ± 0.2 mJy at 3 GHz in 2017-2018 (VLASS) and 2.4 ± 0.2 mJy/beam at 1.37 GHz in 2020-2022 (RACS-mid). At 1.4 GHz and the same resolution it fell to 0.14 of its NVSS brightness, while 55 other sources within 1.5° kept a steady ratio, with a scatter of 0.07. We found no earlier report of this fading."
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
uat:
  - Radio transient sources
  - Tidal disruption
  - Extragalactic radio sources
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 90
  survey: auto
coords:
  ra_deg: 227.2295911
  dec_deg: 37.5582444
  epoch_mjd: null
identifiers:
  - "SDSS J150855.09+373329.7"
  - "FIRST J150855.1+373329"
  - "NVSS J150854+373328"
  - "GB6 J1508+3733"
  - "87GB 150658.6+374440"
  - "LEDA 2103689"
summary_rows:
  - label: "1986-1987, 4.85 GHz"
    value: "39 ± 5 mJy"
    dim: "GB6 catalogue"
  - label: "July 1994, 1.4 GHz"
    value: "14.7 mJy"
    dim: "FIRST catalogue, integrated; peak 13.2 ± 0.15 mJy/beam"
  - label: "1993-1996, 1.4 GHz"
    value: "14.6 ± 0.6 mJy"
    dim: "NVSS catalogue"
  - label: "2017-2018, 3 GHz"
    value: "1.35 ± 0.2 mJy"
    dim: "VLASS epoch 1.1 quick look, mean of two images (1.32 and 1.38)"
  - label: "2020-2022, 1.37 GHz"
    value: "2.4 ± 0.2 mJy/beam"
    dim: "Peak in the RACS-mid map"
  - label: "2019-2020, 0.89 GHz"
    value: "3.3 ± 0.3 mJy/beam"
    dim: "Peak in the RACS-low map"
  - label: "Galaxy"
    value: "post-starburst, z = 0.0291"
    dim: "SDSS; H-delta absorption 7.2 ± 0.3 Å; about 130 Mpc away"
viewer_data:
  plot:
    made_from: {"file": "findings/code/j1508-3733-radio-fading/radio_fluxes.csv", "x": "year", "y": ["flux_mJy"], "err": "error_mJy", "by": "survey", "log": "y"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Radio flux (mJy), each survey at its own frequency"
    y_log: true
    series:
      - label: "GB6 4.85 GHz"
        style: points
        points:
          [[1987.3, 39, 5]]
      - label: "FIRST 1.4 GHz"
        style: points
        points:
          [[1994.58, 14.7, 0.7]]
      - label: "VLASS 3 GHz"
        style: points
        points:
          [[2018, 1.35, 0.2]]
      - label: "RACS-mid 1.37 GHz"
        style: points
        points:
          [[2021, 2.4, 0.2]]
reproduce:
  command: "python findings/code/j1508-3733-radio-fading/check_radio.py"
  files:
    - path: findings/code/j1508-3733-radio-fading/radio_fluxes.csv
      label: The numbers in the chart
    - path: findings/code/j1508-3733-radio-fading/check_radio.py
      label: Measures the galaxy and a steady neighbour in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j1508-3733-radio-fading/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS, FIRST and VLASS catalogues (VizieR); GB6 (HEASARC); SDSS DR18 (SkyServer)"
credit:
  observed_by: "NRAO Green Bank 91 m (GB6), NRAO VLA (NVSS, FIRST, VLASS), CSIRO ASKAP (RACS), SDSS"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "GB6, NVSS, FIRST, VLASS, RACS, SDSS"
  release: "FIRST 14Dec17, VLASS epoch 1 quick look, RACS-low DR1, RACS-mid, SDSS DR18"
  usage_rules: "Public survey data."
known_check:
  date: "2027-01-02"
  sources: ["SIMBAD (object record and its list of 15 papers)", "Transient Name Server (60 arcsec)", "OpenAlex full text (source names, EAH09, ZTF18aaizcpj, post-starburst galaxies with radio fading)", "Ferdinand et al. (arXiv:2612.31539), 16 variable post-starburst galaxies", "French et al. (arXiv:2507.21838)", "Ravi et al. 2022 (ApJ 925, 220)", "Web search", "Skydex"]
  result: "None of these reports radio fading of this galaxy. Ferdinand et al. compared VLASS epochs with each other, which does not show a drop that happened before 2017. NED did not answer on that date. Of the 15 papers in SIMBAD we checked the record, not every full text. Later VLASS epochs and LOFAR maps could not be read."
reported_to: "not yet"
---

## Plain-language summary

This galaxy is about 430 million light-years away. In 1987 its centre was bright in radio. It was weaker in 1994, and today it is very weak. One explanation is that, before 1987, a star came too close to the black hole at the centre and was torn apart, and that we see the glow dying out. The galaxy belongs to a rare type in which this happens more often. A black hole that slowly ran out of gas could also explain it.

## Introduction

When a black hole tears a star apart, the debris can glow in radio for years. [FIRST J153350.8+272729](https://doi.org/10.3847/1538-4357/ac2b33) is the best example of a very old one: it was bright in the Green Bank surveys of 1986-1987 and had almost vanished by 2017. These events [prefer post-starburst galaxies](https://doi.org/10.3847/2041-8205/818/1/L21), which formed many stars and then stopped abruptly.

## Methods

We compared the NVSS maps (1990s) with the RACS-mid maps (2020-2022) between declinations -40° and +49°, with RACS-mid blurred to the NVSS resolution. This source is one of 74 that dropped below a quarter of their NVSS brightness. We then read its values in other surveys.

Within 1.5° of it, 55 other sources above 15 mJy have a scatter of 0.07 in their RACS-mid to NVSS ratio, and the lowest is 0.90 of the median. This source has 0.14. An earlier version of this card, and the AstroNote, gave 218 comparison sources. That was a counting mistake, because map pixels of the same source were counted more than once.

## Results

| Survey | Date | Frequency (GHz) | Flux |
|---|---|---|---|
| GB6 | 1986-1987 | 4.85 | 39 ± 5 mJy |
| NVSS | 1993-1996 | 1.4 | 14.6 ± 0.6 mJy |
| FIRST | July 1994 | 1.4 | 14.7 mJy |
| VLASS | 2017-2018 | 3.0 | 1.35 ± 0.2 mJy |
| RACS-low | 2019-2020 | 0.89 | 3.3 ± 0.3 mJy/beam |
| RACS-mid | 2020-2022 | 1.37 | 2.4 ± 0.2 mJy/beam |

The surveys use different frequencies, so only the 1.4 GHz values can be compared directly. Today the source gets weaker towards high frequency. If that slope (-0.73) holds up to 4.85 GHz, it would now give about 1 mJy there, some 40 times less than in 1987. This is an estimate.

**Place.** The FIRST and VLASS positions agree within 0.5" and lie on the nucleus of the galaxy. NVSS shows no other source within 5.5 arcmin above about 2 mJy, so the Green Bank value belongs to this one.

**Galaxy.** It is a known post-starburst galaxy, called EAH09 in [French et al. 2015](https://doi.org/10.1088/0004-637X/801/1/1). Its SDSS spectrum (June 2003) has deep H-delta absorption and weak emission lines of the LINER type. In the SDSS catalogue the hydrogen lines are as narrow as the others, so there is no sign of a broad component. Its stars have a mass of about 1.6 × 10¹⁰ Suns. The spread of their velocities (76 km/s) suggests a black hole of a few million Suns (estimated from the usual relation between the two), small enough to tear a star like the Sun apart.

**Power.** The 1987 value corresponds to 3.9 × 10³⁹ erg/s at 4.85 GHz, about half of the maximum seen in FIRST J153350.8+272729.

## Discussion

The time, the power, the nuclear place and the type of galaxy all fit a star torn apart before 1987. None of them proves it.

Cautions. The galaxy has signs of a weak active nucleus, and active nuclei vary. A jet that lost its supply would look similar. We do not know when the source switched on, and we did not look for observations before 1986. The VLASS values are from quick-look images, whose scale is uncertain by about 10%. A radio spectrum taken on one date, and very sharp radio images that show whether the source has grown, would help to decide.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
