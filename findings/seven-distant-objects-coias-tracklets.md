---
id: seven-distant-objects-coias-tracklets
name: Seven distant-object candidates from COIAS volunteers' tracklets
short_description: Seven icy bodies 41 to 70 au away, joined up from sightings made by COIAS volunteers
claim: Twenty-nine unmatched Subaru tracklets measured by COIAS volunteers in 2015 to 2017 join into seven orbits at 41
  to 70 au from the Sun. Each covers 31 to 62 days and 3 to 6 nights. One of them, H504855, was already in the catalogue of F. M. Giorgi (HSC0747). This
  links existing sightings. It is not a discovery of the bodies, and most orbits are still uncertain.
claim_type: link of existing observations
status: candidate
kind: Trans-Neptunian object candidates
uat:
- Trans-Neptunian objects
- Kuiper belt
moving: true
batch_count: 7
discoverer: KammaKamma (@KammaKamma), linking tracklets found by COIAS volunteers
discovered_date: '2027-01-01'
viewer: solar-orbit
coords:
  ra_deg: 340.751125
  dec_deg: 1.624278
  epoch_mjd: 57218.5340
identifiers:
- H451644
- H451652
- H451680
- H506536
- H506518
- H506653
- H506531
- H506635
- H506545
- H506543
- H506533
- H506519
- H506584
- H506640
- H506532
- H506515
- H506544
- H506585
- H507314
- H506551
- H506538
- H506525
- H506586
- H393385
- H454359
- H401191
- H504855
- H504863
- H504866
summary_rows:
- label: H451644
  value: 70 au from the Sun, orbit size 51 to 142 au
  dim: tilt 21° · 14 positions · 3 nights · magnitude about 25.2
- label: H506518
  value: 51 au from the Sun, orbit size 47 to 72 au
  dim: tilt 25° · 29 positions · 6 nights · magnitude about 25.6
- label: H506543
  value: 49 au from the Sun, orbit size 39 to 40 au
  dim: tilt 11° · 25 positions · 5 nights · magnitude about 25.1
- label: H506532
  value: 47 au from the Sun, orbit size 36 to 52 au
  dim: tilt 13° · 20 positions · 4 nights · magnitude about 25.4
- label: H507314
  value: 41 au from the Sun, orbit size 42 to 46 au
  dim: tilt 18° · 24 positions · 5 nights · magnitude about 26.0
- label: H393385
  value: 43 au from the Sun, orbit size 49 to 84 au
  dim: tilt 13° · 15 positions · 3 nights · magnitude about 24.1
- label: H504855
  value: 43 au from the Sun, orbit size 43 to 90 au
  dim: already published as HSC0747 by F. M. Giorgi · tilt 3° · 12 positions · 3 nights · magnitude about 25.8
viewer_data:
  orbits_file: findings/code/seven-distant-objects-coias-tracklets/orbits.csv
reproduce:
  command: python3 findings/code/seven-distant-objects-coias-tracklets/orbit_check.py findings/code/seven-distant-objects-coias-tracklets/observations.txt findings/code/seven-distant-objects-coias-tracklets/orbits.csv
  files:
  - path: findings/code/seven-distant-objects-coias-tracklets/orbit_check.py
    label: Second orbit fit, and a prediction of every tracklet from the others
  - path: findings/code/seven-distant-objects-coias-tracklets/observations.txt
    label: The positions used, unchanged from the Isolated Tracklet File
  - path: findings/code/seven-distant-objects-coias-tracklets/orbits.csv
    label: One fitting orbit per object with the allowed ranges
  data_inputs: https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz
credit:
  observed_by: Hyper Suprime-Cam at the Subaru Telescope, Maunakea
  measured_by: COIAS volunteers (Come On! Impacting ASteroids, a citizen science project), who found and measured every
    tracklet here and reported it to the Minor Planet Center (station T09)
  found_by: COIAS volunteers, who found the bodies. KammaKamma, with the AI system Claude (Anthropic), joined the tracklets
data:
  survey: MPC Isolated Tracklet File, Subaru Hyper Suprime-Cam
  release: File downloaded on 1 January 2027
  usage_rules: Credit the COIAS volunteers, the Subaru Telescope and NAOJ, and the Minor Planet Center
known_check:
  date: '2027-01-01'
  sources:
  - Skydex, all text and data tables, by tracklet name, and single-object entries by position (1 January 2027)
  - JPL Small-Body Database, all distant bodies with an orbit, by position; the close ones again with JPL Horizons
  - COIAS two-night candidate list by Mira-Ao, by tracklet name
  - Distant-object list by dkbk, by position
  - GitHub code search, by tracklet name
  - F. M. Giorgi catalogue, Zenodo 25157200, all detections and orbits, by position (added 2 January 2027)
  result: H504855 is HSC0747 (FMG1141) in the Giorgi catalogue of 13 December 2026. No published link found for the other
    six. H451680 is in the two-night list by Mira-Ao, so the volunteers already
    had it as a distant candidate. The nearest known distant body was at least 6 arcminutes away at the time in every case. The Rasbora1337 test of the
    COIAS pairs could not be opened and is unchecked.
reported_to: not yet
---

## Plain-language summary

These look like seven small icy bodies beyond Neptune. The farthest is about 70 times as far from the Sun as the Earth is. Volunteers of the Japanese COIAS project spotted them in Subaru Telescope pictures, but the single sightings were never joined together. I worked out which ones belong to the same body. One of the seven had already been published by someone else.

## Introduction

COIAS volunteers look for moving objects in public Subaru images. Sightings that cannot be tied to a known body wait in the Isolated Tracklet File of the Minor Planet Center. I searched that file for slow sightings that share one orbit.

## Methods

I fitted each group over a grid of distances and radial speeds, with the pull of the Sun and the mass of the giant planets. Orbits within 2 sigma of the best fit give the ranges below. I then compared each orbit with all other Subaru tracklets within 75 days, which added H506536, H506533, H506543 and H506586. The attached script repeats the fit with a different method.

## Results

| Object | Tracklets | Dates | Distance from the Sun (au) | Orbit size a (au) | Fit error (arcsec) |
|---|---|---|---|---|---|
| H451644 | H451644, H451652, H451680 | 2015-07-15 to 2015-08-20 | 69.7 to 70.5 | 51 to 142 | 0.11 |
| H506518 | H506536, H506518, H506653, H506531, H506635, H506545 | 2017-01-21 to 2017-02-23 | 50.8 to 51.4 | 47 to 72 | 0.17 |
| H506543 | H506543, H506533, H506519, H506584, H506640 | 2017-01-02 to 2017-03-04 | 48.9 to 49.1 | 39 to 40 | 0.15 |
| H506532 | H506532, H506515, H506544, H506585 | 2017-01-21 to 2017-02-23 | 46.4 to 46.9 | 36 to 52 | 0.12 |
| H507314 | H507314, H506551, H506538, H506525, H506586 | 2016-12-23 to 2017-02-23 | 41.1 to 41.2 | 42 to 46 | 0.15 |
| H393385 | H393385, H454359, H401191 | 2015-07-15 to 2015-08-20 | 43.2 to 43.4 | 49 to 84 | 0.09 |
| H504855 | H504855, H504863, H504866 | 2017-01-23 to 2017-02-23 | 42.6 to 43.0 | 43 to 90 | 0.12 |

With typical dark to medium surfaces (reflecting 4 to 20% of the light), H451644 would be roughly 130 to 290 km across and the others roughly 30 to 180 km. The brightness comes from several filters, so this is only a rough guide.

## Discussion

**How sure are the links?** H506518, H506543, H506532 and H507314 have four to six tracklets each. When one in the middle of the arc is left out, the others predict it to 0.4 arcsec or better. At the ends of the arcs the misses reach 2.7 arcsec, as expected for such short arcs.

H451644, H393385 and H504855 are weaker. They have only three tracklets on three nights each. Leaving out the last night shifts its predicted place by about 14, 14 and 92 arcsec. An unrelated tracklet with the right motion would fit such a pair about once in 100,000 tries or less. Many thousands of pairs were tried. A control run with the sky mirrored east to west gave no false links, so chance is unlikely but not ruled out.

**How sure are the orbits?** The distances are good to about 1 au or better. The orbit sizes are not, above all for H451644, H393385, H504855 and H506518. The orbit drawn for each object is one from the middle of its allowed range. A search of other years of the same Subaru file found no further sightings.

## Acknowledgements

Every tracklet used here was found and measured by COIAS volunteers. The finds are theirs first. Thank you to all of them, and to Mira-Ao and dkbk for sharing their lists.

## Corrections

**2 January 2027: H504855 was already published.** The body made of H504855, H504863 and H504866 is HSC0747 (FMG1141) in the [catalogue of F. M. Giorgi](https://doi.org/10.5281/zenodo.25157200), dated 13 December 2026. I had not checked that catalogue before publishing. Credit for this link belongs to Giorgi.

- Four measurements come from the same exposures on all three nights and agree to 0.3 arcsec or better.
- The Giorgi orbit predicts our first and last positions to 0.4 arcsec.
- That orbit covers 2016 to 2019 and is far better than mine: 43.41 au in size, nearly circular (e 0.016), tilt 2.70°. Mine allowed 43 to 90 au. The doubt about a chance link no longer applies to this body.

None of the other six matches a detection or an orbit in that catalogue.
