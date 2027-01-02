---
id: j1253-1118-radio-fading
name: "J1253-1118 in MCG-02-33-044"
short_description: "A radio source on the disc of a spiral galaxy has faded about five times since the 1990s. It may be an old explosion."
claim: "Candidate decades-old radio transient projected on the disc of the spiral galaxy MCG-02-33-044 (z = 0.0209), 20.5 arcsec (9.4 kpc) from its nucleus. It gave 20.5 ± 0.8 mJy at 1.4 GHz in the 1990s (NVSS) and 3.7 mJy at 1.37 GHz in 2020-2022 (RACS-mid). At the same resolution it fell to 0.22 of its NVSS brightness, while 79 other sources in the field kept a ratio of 1 with a scatter of 0.10. A background source is not excluded. We found no earlier report of this fading."
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
uat:
  - Radio transient sources
  - Supernovae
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
  ra_deg: 193.450693
  dec_deg: -11.307996
  epoch_mjd: null
identifiers:
  - "MCG-02-33-044"
  - "PGC 43824"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "20.5 ± 0.8 mJy"
    dim: "NVSS catalogue"
  - label: "1997-1998, 0.352 GHz"
    value: "not detected, below about 18 mJy"
    dim: "WISH catalogue, 5 sigma limit"
  - label: "2019-2020, 0.89 GHz"
    value: "5.4 ± 1.2 mJy"
    dim: "RACS-low catalogue"
  - label: "2020-2022, 1.37 GHz"
    value: "3.7 mJy"
    dim: "RACS-mid catalogue"
  - label: "VLASS, 3 GHz"
    value: "2.18 ± 0.30 mJy"
    dim: "Quick-look catalogue; point source"
  - label: "Place"
    value: "20.5 arcsec from the nucleus"
    dim: "9.4 kpc in projection at 94 Mpc"
viewer_data:
  plot:
    made_from: {"file": "findings/code/j1253-1118-radio-fading/radio_fluxes.csv", "x": "year", "y": ["flux_mJy"], "err": "error_mJy", "by": "survey"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Radio flux at 1.4 GHz (mJy)"
    series:
      - label: "NVSS 1.4 GHz"
        style: points
        points:
          [[1995, 20.5, 0.8]]
      - label: "RACS-mid 1.37 GHz"
        style: points
        points:
          [[2021, 3.72, 0.4]]
reproduce:
  command: "python findings/code/j1253-1118-radio-fading/check_radio.py"
  files:
    - path: findings/code/j1253-1118-radio-fading/radio_fluxes.csv
      label: The numbers in the chart
    - path: findings/code/j1253-1118-radio-fading/check_radio.py
      label: Blurs RACS-mid to the NVSS beam and compares this source with its neighbours
    - path: findings/code/j1253-1118-radio-fading/neighbours.csv
      label: This source (first row) and the 79 comparison sources
    - path: findings/code/j1253-1118-radio-fading/map_values.csv
      label: Values measured in the three maps
    - path: findings/code/j1253-1118-radio-fading/wish_check.csv
      label: Sources of similar NVSS flux around this one and whether WISH lists them
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS, RACS and VLASS catalogues (VizieR); WISH, PMN and Texas catalogues (HEASARC); TGSS map (CDS); DESI Legacy Surveys DR10 images (CDS)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ASKAP (RACS), WSRT (WISH), GMRT (TGSS), DESI Legacy Surveys"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, WISH, TGSS, RACS, VLASS, DESI Legacy Surveys"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS quick look, Legacy Surveys DR10"
  usage_rules: "Public survey data."
known_check:
  date: "2027-01-02"
  sources: ["SIMBAD", "Transient Name Server (60 arcsec)", "OpenAlex full text (source names, SN 2025afeo)", "Web search", "Skydex"]
  result: "None of these reports radio fading here. The Transient Name Server lists SN 2025afeo, a Type Ib supernova of November 2025, 7.9 arcsec away; it is a different event. NED did not answer on that date. The search for infrared and optical counterparts in VizieR had interruptions and may be incomplete."
reported_to: "not yet"
---

## Plain-language summary

MCG-02-33-044 is a spiral galaxy about 310 million light-years away. In the 1990s there was a radio source on its disc, far from the centre. Today that source is about five times fainter. It may be the glow of a star that exploded decades ago without anyone noticing. It could also be a more distant object that happens to lie behind the galaxy, so this is only a candidate.

## Introduction

Some stellar explosions shine in radio for decades. A few were found in radio first, such as [SN 1982aa in Mrk 297](https://doi.org/10.3847/1538-4357/abccd9), and the cause of [FIRST J141918.9+394036](https://arxiv.org/abs/1808.08964), a very powerful source that faded over decades, is still discussed.

## Methods

We compared the NVSS maps (1990s) with the RACS-mid maps (2020-2022) between declinations -40° and +49°, with RACS-mid blurred to the NVSS resolution. This source is one of 74 that dropped below a quarter of their NVSS brightness in that search. We then read its catalogue values in other surveys.

Within 1.5° there are 79 other separate NVSS sources above 15 mJy. Their RACS-mid to NVSS ratios, divided by the median, have a scatter of 0.10 and go from 0.72 to 1.81. This source has 0.22. The script attached to this entry repeats the comparison from the public maps.

## Results

| Survey | Date | Frequency (GHz) | Flux (mJy) |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | 20.5 ± 0.8 |
| WISH | 1997-1998 | 0.352 | not detected, < 18 |
| RACS-low | 2019-2020 | 0.89 | 5.4 ± 1.2 |
| RACS-mid | 2020-2022 | 1.37 | 3.7 |
| RACS-high | date not retrieved | 1.66 | 2.6 |
| VLASS | date not retrieved | 3.0 | 2.18 ± 0.30 |

**Drop.** 5.5 times between the two catalogue values near 1.4 GHz, and 4.5 times between the maps at the same resolution.

**Place.** The source is 20.5" from the nucleus, 9.4 kpc in projection at 94 Mpc, so it is not the central black hole. The DESI Legacy Surveys image in the g band shows a faint blue knot near the position.

**Spectrum now.** The modern values fall with frequency with an index of about -0.75, as expected from thin synchrotron emission. They were not taken on the same day.

**Spectrum in the 1990s.** The [WISH survey](https://doi.org/10.1051/0004-6361:20021115) mapped this field at 352 MHz between autumn 1997 and spring 1998 and does not list the source. Its limit is about 18 mJy (5 sigma). With today's spectrum, a 20.5 mJy source at 1.4 GHz would give about 58 mJy there. To test the catalogue we took the 33 other NVSS sources of 16 to 26 mJy within 1.5°. Judging by their TGSS and RACS-low values, 24 of them should exceed 20 mJy at 352 MHz, and WISH lists 22. So the source either had a flat or rising spectrum at that time (index above about +0.07 between 352 MHz and 1.4 GHz), or it had already faded about three times since the NVSS observation. WISH missing it by accident is possible but unlikely.

**Before 1990.** We found no older detection. The PMN survey of 1990 (limit about 42 mJy at 4.85 GHz) and the older Texas survey (365 MHz) do not list it, but they are not deep enough to say whether it was there. The NRAO archive was offline on the date of the check.

**Power.** If it is in the galaxy, the 1.4 GHz luminosity was about 2.2 × 10²⁹ erg/s/Hz in the 1990s and is about 4 × 10²⁸ now. That is very high: similar to the peak of FIRST J141918.9+394036 and above the published peaks of ordinary radio supernovae.

## Discussion

The place, the fading and the spectrum fit an old, very powerful explosion. The change of spectrum does too: young radio supernovae are opaque at low frequency and become transparent as they expand. None of this proves it.

Cautions. A variable active galaxy behind the disc would look similar, and flares in such galaxies can also have rising spectra. We have no spectrum of the blue knot and no redshift for the radio source. A rough estimate gives a chance of order 1% that one of our fading sources falls by accident this close to a galaxy this bright. The high luminosity also makes the background explanation more attractive. NVSS has a beam of 45", so its value may include some emission from the galaxy itself.

**SN 2025afeo.** The [GOTO survey found this Type Ib supernova](https://www.wis-tns.org/object/2025afeo) on 29 November 2025 in the same galaxy, 7.9" (about 3.6 kpc in projection) from the radio source. It cannot explain a source that was already bright in the 1990s. Anyone who observes it in radio should know that this older source is next to it.

An optical spectrum of the knot and a sharp radio image would help to decide.

## Corrections

- **2027-01-02:** Added the WISH limit of 1997-1998 and the search for older radio data. The other values are unchanged.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
