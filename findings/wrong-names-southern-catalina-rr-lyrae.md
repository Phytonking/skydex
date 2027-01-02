---
id: wrong-names-southern-catalina-rr-lyrae
name: "33 Star Names in J/MNRAS/446/2251 That Give a Place Far From the Row's Position"
short_description: "Siding Spring Survey star names that point 8 to 137 degrees from the stars that bear them"
claim: "In VizieR table J/MNRAS/446/2251/table2 (10540 RR Lyrae stars), 33 SSS names give a place 8 to 137 degrees from the star in the same row. For 32, Gaia DR3 has an RR Lyrae star of the row's period at the row's position, so the position and period fit a star there and the name does not. The origin of these names is unknown. AAVSO VSX uses 24 of these names."
claim_type: audit
kind: literature-correction
batch_count: 33
uat:
  - "RR Lyrae variable stars"
  - "Catalogs"
  - "Astronomy databases"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "J/MNRAS/446/2251"
  - "SSS_J010813.1-163551"
  - "SSS_J092942.0-154231"
  - "arXiv:1410.7653"
summary_rows:
  - label: "Names that do not fit"
    value: "33"
    dim: "of 10540 rows; 24 are primary names in VSX"
  - label: "Offset"
    value: "8 to 137"
    dim: "degrees, median 67"
  - label: "Row position supported by Gaia"
    value: "32"
    dim: "RR Lyrae star with the row's period there"
  - label: "Period window"
    value: "0.491 to 0.510 d"
    dim: "all 33, against 697 of all 10540 rows"
reproduce:
  command: "python3 findings/code/wrong-names-southern-catalina-rr-lyrae/check.py"
  files:
    - path: findings/code/wrong-names-southern-catalina-rr-lyrae/check.py
      label: "Turns all 10,540 names into coordinates, finds the 33 again and repeats every comparison from the saved rows, offline (Python standard library)"
    - path: findings/code/wrong-names-southern-catalina-rr-lyrae/rows.csv
      label: "Result: the 33 rows with both places and what Gaia, VSX and SIMBAD have there"
    - path: findings/code/wrong-names-southern-catalina-rr-lyrae/table2.csv
      label: "Name, position and period of all 10,540 rows, in VizieR row order"
    - path: findings/code/wrong-names-southern-catalina-rr-lyrae/survey_rows.csv
      label: "The same rows in the survey's own download: the 33, and the rows at the named places"
    - path: findings/code/wrong-names-southern-catalina-rr-lyrae/gaia_rr_lyrae.csv
      label: "Gaia DR3 RR Lyrae stars at both places, and at 300 rows with fitting names"
    - path: findings/code/wrong-names-southern-catalina-rr-lyrae/control.csv
      label: "Gaia periods for 50 random rows with fitting names"
    - path: findings/code/wrong-names-southern-catalina-rr-lyrae/vsx_rows.csv
      label: "VSX entries under these names"
    - path: findings/code/wrong-names-southern-catalina-rr-lyrae/simbad_rows.csv
      label: "SIMBAD positions for these names"
    - path: findings/code/wrong-names-southern-catalina-rr-lyrae/chart.csv
      label: "The numbers in the chart"
  data_inputs: "VizieR J/MNRAS/446/2251 and B/vsx; the survey's download SSS_RRL.tar.gz; SIMBAD; Gaia DR3 gaia_source and vari_rrlyrae; arXiv:1410.7653"
credit:
  observed_by: "Siding Spring Survey (Catalina Sky Survey); Gaia (ESA)"
  measured_by: "Torrealba and colleagues (RR Lyrae catalogue); Gaia DPAC (periods)"
  found_by: "Comparison by Tim Swanson (@collectrix)"
data:
  survey: "Siding Spring Survey; VizieR J/MNRAS/446/2251; Gaia DR3"
  release: "as read on 2027-01-01 and 2027-01-02"
  usage_rules: "Public catalogues."
known_check:
  date: "2027-01-02"
  sources:
    - "Skydex index, 2027-01-01"
    - "DataCite (which covers Zenodo), Crossref and arXiv searches, 2027-01-01"
    - "NASA ADS, 2027-01-02, judged mostly from titles and abstracts"
  result: "We found no note of this. Only 4 of the 33 names were searched in ADS full text. Not opened: the journal's copy of the table and any erratum there, the CDS server in Strasbourg, and the VizieR ReadMe page (not available; the ReadMe in the survey's download has no note on the names)."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/wrong-names-southern-catalina-rr-lyrae/chart.csv", "x": "period", "y": ["gaia"], "by": "where"}
    mode: "scatter"
    x_label: "Period in the row (days)"
    y_label: "Period Gaia DR3 gives (days)"
    series:
      - label: "At the row's position"
        style: points
        points:
          [[0.49168, 0.49168], [0.49467, 0.49467], [0.50248, 0.50247], [0.50259, 0.50259], [0.50867, 0.50865], [0.49226, 0.49226], [0.50954, 0.50954], [0.49309, 0.49308],
           [0.50767, 0.50767], [0.49316, 0.49316], [0.49151, 0.49149], [0.50302, 0.50301], [0.50469, 0.5047], [0.50748, 0.5075], [0.50598, 0.50593], [0.50445, 0.50445],
           [0.50292, 0.50293], [0.49591, 0.49589], [0.50448, 0.50448], [0.49143, 0.49143], [0.50428, 0.50428], [0.50567, 0.50565], [0.50346, 0.5035], [0.50198, 0.62903],
           [0.49118, 0.49119], [0.50597, 0.50598], [0.50329, 0.50329], [0.49296, 0.49296], [0.49507, 0.49508], [0.50226, 0.50225], [0.5051, 0.50509], [0.50413, 0.50414],
           [0.50612, 0.50612]]
      - label: "At the place the name gives"
        style: points
        points:
          [[0.49168, 0.49435], [0.49467, 0.50799], [0.50248, 0.50597], [0.50259, 0.50126], [0.50867, 0.50473], [0.49226, 0.49526], [0.50954, 0.50534], [0.49309, 0.50926],
           [0.50767, 0.50287], [0.49316, 0.50616], [0.49151, 0.49168], [0.50302, 0.49265], [0.50469, 0.5401], [0.50748, 0.5045], [0.50598, 0.50161], [0.50445, 0.49233],
           [0.50292, 0.49403], [0.49591, 0.50573], [0.50448, 0.49294], [0.49143, 0.50649], [0.50428, 0.50621], [0.50567, 0.49269], [0.50198, 0.49154], [0.49118, 0.49618],
           [0.50597, 0.49275], [0.49296, 0.49093], [0.49507, 0.5056], [0.50226, 0.4951], [0.50413, 0.50207], [0.50612, 0.49669]]
---

## Plain-language summary

Survey star names are usually made from the star's position on the sky. In one list of 10540 pulsating stars, 33 names point to places far away from the stars that carry them.

## Introduction

Torrealba and colleagues published 10540 RR Lyrae stars found in the Siding Spring Survey. Each has a name of the form SSS J, followed by its coordinates. SIMBAD and the AAVSO variable star index (VSX) took names from this list.

## Methods

Each name was turned back into coordinates and compared with the position in its row. Where they differ by over 60 arcsec, Gaia DR3 RR Lyrae stars within 5 arcsec were looked up at both places. Periods agreeing within 0.2% count as the same. Fifty random rows with correct names had the same test.

## Results

10507 names agree with their rows. The other 33 are off by 8 to 137 degrees, so no rounding or unit slip explains them.

| Name | Row position (deg) | Row period (d) | Gaia period there (d) |
|---|---|---|---|
| SSS J010813.1-163551 | 271.089, -63.024 | 0.50612 | agrees |
| SSS J093607.7-122404 | 248.931, -17.300 | 0.49467 | agrees |
| SSS J145618.9-161900 | 325.995, -32.335 | 0.50448 | agrees |

At the row's position Gaia has an RR Lyrae star of the same period for 32 of the 33. The control gave 46 of 50, and a separate one 272 of 300. Because the 33 periods lie close together, a wrong star of this set would share the period about 13 times in 100. At the place the name gives, 30 have an RR Lyrae star too, but only one with a matching period.

Each of the 33 names points to another row of the same table, within 10 arcsec. For 28 of them that row's other name is the same designation with CSS in place of SSS. The names seem to belong to those stars.

All 33 have periods between 0.491 and 0.510 d, where only 697 of the 10540 rows lie.

SIMBAD attaches 30 of the names to the star at the row's position and 3 to the object at the name's place. VSX uses 24 as the star's main name.

## How to use these rows

Take the position from the row, not from the name. To find a star by one of these names in SIMBAD or VSX, check the coordinates that come back against `rows.csv`.

## Limits

The exception to the period test is row 6463 (SSS J092942.0-154231). Its name is also on row 98, which is at the named place, and Gaia gives 0.629 d at row 6463's position. We read the VizieR copy through the IDIA mirror; the survey's own download of the table (table2.dat, with a CDS-format ReadMe) has the same names, rows and positions, so the names are not a fault of the mirror. We do not know at which step they arose. The preprint shows only an extract of the table, and the journal's file was not opened. The positions and periods of these rows can still be used.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
