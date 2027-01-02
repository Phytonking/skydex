---
id: rosat-2rxs-observation-dates
name: "ROSAT 2RXS Catalogue: Observation Dates in 41,225 Rows and the Satellite Clock"
short_description: "Rows whose UT dates are 10,390 s later than their own clock readings give, and how to correct them"
claim: "In the 2RXS ROSAT all-sky survey catalogue (J/A+A/588/A103; HEASARC table rass2rxs) 41,225 of 135,118 rows have a UT start date, end date or both that is 10,390 s (2 h 53 min 10 s) later than the satellite clock reading on the same row gives. The affected dates are those, and only those, with clock readings from 16,579,678 to 22,571,989 s (10 December 1990 to 18 February 1991). Correct them with MJD = 48043.879745 + clock/86400."
claim_type: audit
kind: literature-correction
batch_count: 41225
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "X-ray surveys"
  - "X-ray sources"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-02"
identifiers:
  - "2RXS J/A+A/588/A103"
  - "HEASARC rass2rxs"
summary_rows:
  - label: "Rows with a late date"
    value: "41,225 of 135,118"
    dim: "start 27,097; end 40,425"
  - label: "Size of the shift"
    value: "10,390 s"
    dim: "no spread in the shifted values"
  - label: "End minus start off by 10,390 s"
    value: "14,928 rows"
    dim: "one date shifted, one not"
  - label: "Correction"
    value: "48043.879745 + clock/86400"
    dim: "MJD, UT; good to a few seconds"
reproduce:
  command: "python3 findings/code/rosat-2rxs-observation-dates/check.py"
  files:
    - path: findings/code/rosat-2rxs-observation-dates/affected_rows_a.csv
      label: "All 41,225 rows: name and which date (1 start, 2 end, 3 both), part A"
    - path: findings/code/rosat-2rxs-observation-dates/affected_rows_b.csv
      label: "All 41,225 rows: name and which date (1 start, 2 end, 3 both), part B"
    - path: findings/code/rosat-2rxs-observation-dates/sample_rows.csv
      label: "Sample with clock readings and dates, shifted and not shifted"
    - path: findings/code/rosat-2rxs-observation-dates/ephemsc-ut.dat
      label: "ROSAT clock to UT calibration points, as served by HEASARC"
    - path: findings/code/rosat-2rxs-observation-dates/event_file_headers.csv
      label: "Header values of two survey event files"
    - path: findings/code/rosat-2rxs-observation-dates/rxs1_shifted.csv
      label: "1RXS end dates for rows with a shifted 2RXS end date"
    - path: findings/code/rosat-2rxs-observation-dates/rxs1_control_a.csv
      label: "1RXS end dates for the other matched rows (control), part A"
    - path: findings/code/rosat-2rxs-observation-dates/rxs1_control_b.csv
      label: "1RXS end dates for the other matched rows (control), part B"
    - path: findings/code/rosat-2rxs-observation-dates/vizier20.tsv
      label: "Twenty rows of the authors' table at VizieR"
    - path: findings/code/rosat-2rxs-observation-dates/check.py
      label: "Recomputes the numbers (Python standard library)"
    - path: findings/code/rosat-2rxs-observation-dates/chart.csv
      label: "Every 200th row by clock reading: start date minus clock form"
  data_inputs: "HEASARC tables rass2rxs and rassfsc by TAP, ROSAT event files and guest observer documents at HEASARC, VizieR J/A+A/588/A103 at the IDIA mirror, all read 2027-01-02"
credit:
  observed_by: "ROSAT (DLR, with NASA and the UK)"
  measured_by: "Boller and others 2016, Max Planck Institute for Extraterrestrial Physics"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "ROSAT All-Sky Survey"
  release: "2RXS"
  usage_rules: "Public archive data; cite Boller and others 2016 and the HEASARC."
known_check:
  date: "2027-01-02"
  sources:
    - "HEASARC help page of rass2rxs"
    - "Boller and others 2016 (arXiv:1609.09244)"
    - "HEASARC ROSAT problem notes (rosat/problems) and clock documents (rosat/doc/rosat)"
    - "Skydex findings; arXiv, Zenodo and Crossref searches"
  result: "We found no statement that the 2RXS dates and clock readings disagree."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/rosat-2rxs-observation-dates/chart.csv", "x": "clock_start_million_s", "y": ["date_minus_clock_s"]}
    mode: "scatter"
    x_label: "Satellite clock at start (million s)"
    y_label: "Start date minus clock form (s)"
    series:
      - label: "Start date minus clock form (s)"
        style: points
        points:
          [[3.43, 0], [3.43, 0], [3.43, 0], [3.43, 0], [3.43, 0], [3.43, 0], [3.43, 0], [3.43, 0],
           [3.43, 0], [3.43, 0], [3.44, 0], [3.45, 0], [3.45, 0], [3.45, 0], [3.45, 0], [3.45, 0],
           [3.46, 0], [3.46, 0], [3.47, 0], [3.47, 0], [3.47, 0], [3.48, 0], [3.51, 0], [3.54, 0],
           [3.56, 0], [3.58, 0], [3.61, 0], [3.63, 0], [3.66, 0], [3.68, 0], [3.71, 0], [3.73, 0],
           [3.76, 0], [3.79, 0], [3.81, 0], [3.81, 0], [3.81, 0], [3.81, 0], [3.81, 0], [3.82, 0],
           [3.82, 0], [3.82, 0], [3.83, 0], [3.83, 0], [3.84, 0], [3.84, 0], [5.04, 0], [5.04, 0],
           [5.05, 0], [5.05, 0], [5.05, 0], [5.05, 0], [5.05, 0], [5.07, 0], [5.07, 0], [5.07, 0],
           [5.07, 0], [5.07, 0], [5.08, 0], [5.09, 0], [5.11, 0], [5.14, 0], [5.16, 0], [5.19, 0],
           [5.21, 0], [5.24, 0], [5.26, 0], [5.28, 0], [5.31, 0], [5.33, 0], [5.36, 0], [5.38, 0],
           [5.41, 0], [5.43, 0], [5.45, 0], [5.49, 0], [5.5, 0], [5.52, 0], [5.54, 0], [5.57, 0],
           [5.59, 0], [5.62, 0], [5.65, 0], [5.67, 0], [5.7, 0], [5.72, 0], [5.75, 0], [5.78, 0],
           [5.8, 0], [5.83, 0], [5.85, 0], [5.87, 0], [5.9, 0], [5.93, 0], [5.95, 0], [5.97, 0],
           [6, 0], [6.02, 0], [6.04, 0], [6.08, 0], [6.1, 0], [6.12, 0], [6.16, 0], [6.18, 0],
           [6.21, 0], [6.24, 0], [6.27, 0], [6.29, 0], [6.32, 0], [6.35, 0], [6.37, 0], [6.4, 0],
           [6.43, 0], [6.46, 0], [6.47, 0], [6.5, 0], [6.52, 0], [6.55, 0], [6.57, 0], [6.6, 0],
           [6.63, 0], [6.74, 0], [6.74, 0], [6.74, 0], [6.74, 0], [6.75, 0], [6.77, 0], [6.79, 0],
           [6.81, 0], [6.84, 0], [6.87, 0], [6.89, 0], [6.92, 0], [6.95, 0], [6.97, 0], [7, 0],
           [7.03, 0], [7.06, 0], [7.08, 0], [7.11, 0], [7.13, 0], [7.16, 0], [7.19, 0], [7.21, 0],
           [7.23, 0], [7.26, 0], [7.29, 0], [7.31, 0], [7.34, 0], [7.37, 0], [7.39, 0], [7.42, 0],
           [7.45, 0], [7.46, 0], [7.49, 0], [7.53, 0], [7.55, 0], [7.57, 0], [7.61, 0], [7.63, 0],
           [7.65, 0], [7.68, 0], [7.71, 0], [7.73, 0], [7.75, 0], [7.78, 0], [7.8, 0], [7.83, 0],
           [7.85, 0], [7.87, 0], [7.89, 0], [7.91, 0], [7.93, 0], [7.96, 0], [7.98, 0], [8, 0],
           [8.03, 0], [8.06, 0], [8.08, 0], [8.1, 0], [8.13, 0], [8.15, 0], [8.17, 0], [8.19, 0],
           [8.22, 0], [8.24, 0], [8.26, 0], [8.29, 0], [8.31, 0], [8.34, 0], [8.36, 0], [8.39, 0],
           [8.41, 0], [8.44, 0], [8.47, 0], [8.49, 0], [8.51, 0], [8.55, 0], [8.57, 0], [8.6, 0],
           [8.64, 0], [8.66, 0], [8.69, 0], [8.73, 0], [8.75, 0], [8.78, 0], [8.82, 0], [8.84, 0],
           [8.88, 0], [8.91, 0], [8.93, 0], [8.96, 0], [8.99, 0], [9.02, 0], [9.05, 0], [9.08, 0],
           [9.11, 0], [9.15, 0], [9.17, 0], [9.19, 0], [9.23, 0], [9.26, 0], [9.28, 0], [9.32, 0],
           [9.35, 0], [9.37, 0], [9.4, 0], [9.43, 0], [9.45, 0], [9.48, 0], [9.5, 0], [9.53, 0],
           [9.55, 0], [9.58, 0], [9.61, 0], [9.63, 0], [9.66, 0], [9.68, 0], [9.71, 0], [9.75, 0],
           [9.76, 0], [9.79, 0], [9.82, 0], [9.84, 0], [9.87, 0], [9.89, 0], [9.93, 0], [9.96, -1],
           [9.99, -1], [10.03, -1], [10.07, -1], [10.1, -1], [10.12, -1], [10.15, -1], [10.18, -1], [10.2, -1],
           [10.23, -1], [10.26, -1], [10.28, -1], [10.31, -1], [10.34, -1], [10.36, -1], [10.38, -1], [10.42, -1],
           [10.44, -1], [10.47, -1], [10.5, -1], [10.52, -1], [10.55, -1], [10.57, -1], [10.6, -1], [10.63, -1],
           [10.66, -1], [10.69, -1], [10.72, -1], [10.74, -1], [10.77, -1], [10.81, -1], [10.83, -1], [10.86, -1],
           [10.89, -1], [10.91, -1], [10.94, -1], [10.97, -1], [10.99, -1], [11.03, -1], [11.05, -1], [11.08, -1],
           [11.11, -1], [11.14, -1], [11.19, -1], [11.22, -1], [11.25, -1], [11.31, -1], [11.31, -1], [11.33, -1],
           [11.37, -1], [11.39, -1], [11.42, -1], [11.47, -1], [11.52, -1], [11.6, -1], [11.6, -1], [11.62, -1],
           [11.63, -1], [11.65, -1], [11.67, -1], [11.72, -1], [11.75, -1], [11.85, -1], [11.85, -1], [11.85, -1],
           [11.87, -1], [11.89, -1], [11.9, -1], [11.93, -1], [11.96, -1], [11.98, -1], [12, -1], [12.03, -1],
           [12.06, -1], [12.09, -1], [12.16, -1], [12.16, -1], [12.17, -1], [12.19, -1], [12.22, -1], [12.24, -1],
           [12.26, -1], [12.28, -1], [12.31, -1], [12.33, -1], [12.35, -1], [12.38, -1], [12.4, -1], [12.42, -1],
           [12.44, -1], [12.47, -1], [12.49, -1], [12.51, -1], [12.53, -1], [12.55, -1], [12.57, -1], [12.59, -1],
           [12.62, -1], [12.65, -1], [12.67, -1], [12.68, -1], [12.71, -1], [12.73, -1], [12.74, -1], [12.76, -1],
           [12.78, -1], [12.81, -1], [12.83, -1], [12.85, -1], [12.87, -1], [12.9, -1], [12.91, -1], [12.93, -1],
           [12.95, -1], [12.98, -1], [12.99, -1], [13.02, -1], [13.04, -1], [13.06, -1], [13.08, -1], [13.1, -1],
           [13.12, -1], [13.14, -1], [13.16, -1], [13.18, -1], [13.2, -1], [13.22, -1], [13.24, -1], [13.26, -1],
           [13.28, -1], [13.3, -1], [13.33, -1], [13.34, -1], [13.36, -1], [13.38, -1], [13.4, -1], [13.42, -1],
           [13.44, -1], [13.45, -1], [13.47, -1], [13.5, -1], [13.51, -1], [13.53, -1], [13.56, -1], [13.58, -1],
           [13.6, -1], [13.62, -1], [13.64, -1], [13.67, -1], [13.69, -1], [13.72, -1], [13.77, -1], [13.78, -1],
           [13.79, -1], [13.81, -1], [13.83, -1], [13.85, -1], [13.87, -1], [13.89, -1], [13.92, -1], [13.94, -1],
           [13.96, -1], [13.98, -1], [14.01, -1], [14.02, -1], [14.04, -1], [14.07, -1], [14.09, -1], [14.11, -1],
           [14.13, -1], [14.16, -1], [14.18, -1], [14.21, -1], [14.23, -1], [14.26, -1], [14.28, -1], [14.3, -1],
           [14.33, -1], [14.35, -1], [14.38, -1], [14.4, -1], [14.43, -1], [14.45, -1], [14.47, -1], [14.51, -1],
           [14.53, -1], [14.55, -1], [14.57, -1], [14.61, -1], [14.62, -1], [14.65, -1], [14.69, -1], [14.7, -1],
           [14.72, -1], [14.76, -1], [14.79, -1], [14.82, -1], [14.85, -1], [14.88, -1], [14.89, -1], [14.93, -1],
           [14.95, -1], [14.97, -1], [15, -1], [15.03, -1], [15.04, -1], [15.06, -1], [15.1, -1], [15.12, -1],
           [15.14, -1], [15.17, -1], [15.2, -1], [15.21, -1], [15.23, -1], [15.27, -1], [15.29, -1], [15.31, -1],
           [15.32, -1], [15.34, -1], [15.37, -1], [15.39, -1], [15.4, -1], [15.43, -1], [15.45, -1], [15.47, -1],
           [15.49, -1], [15.51, -1], [15.53, -1], [15.55, -1], [15.57, -1], [15.59, -1], [15.62, -1], [15.64, -1],
           [15.66, -1], [15.68, -1], [15.71, -1], [15.72, -1], [15.74, -1], [15.75, -1], [15.77, -1], [15.79, -1],
           [15.81, -1], [15.83, -1], [15.85, -1], [15.87, -1], [15.89, -1], [15.91, -1], [15.92, -1], [15.95, -1],
           [15.97, -1], [15.99, -1], [16.01, -1], [16.03, -1], [16.05, -1], [16.07, -1], [16.09, -1], [16.11, -1],
           [16.14, -1], [16.16, -1], [16.17, -1], [16.19, -1], [16.22, -1], [16.24, -1], [16.26, -1], [16.28, -1],
           [16.3, -1], [16.32, -1], [16.34, -1], [16.36, -1], [16.39, -1], [16.41, -1], [16.43, -1], [16.45, -1],
           [16.47, -1], [16.49, -1], [16.51, -1], [16.52, -1], [16.55, -1], [16.57, -1], [16.59, 10390], [16.61, 10390],
           [16.63, 10390], [16.65, 10390], [16.67, 10390], [16.69, 10390], [16.71, 10390], [16.73, 10390], [16.75, 10390], [16.77, 10390],
           [16.79, 10390], [16.82, 10390], [16.83, 10390], [16.85, 10390], [16.87, 10390], [16.89, 10390], [16.92, 10390], [16.94, 10390],
           [16.95, 10390], [16.97, 10390], [16.99, 10390], [17.01, 10390], [17.02, 10390], [17.05, 10390], [17.07, 10390], [17.1, 10390],
           [17.11, 10390], [17.13, 10390], [17.16, 10390], [17.18, 10390], [17.2, 10390], [17.23, 10390], [17.26, 10390], [17.3, 10390],
           [18.06, 10390], [18.07, 10390], [18.09, 10390], [18.1, 10390], [18.12, 10390], [18.15, 10390], [18.18, 10390], [18.2, 10390],
           [18.22, 10390], [18.24, 10390], [18.26, 10390], [18.29, 10390], [18.31, 10390], [18.33, 10390], [18.35, 10390], [18.37, 10390],
           [18.39, 10390], [18.41, 10390], [18.43, 10390], [18.45, 10390], [18.47, 10390], [18.48, 10390], [18.51, 10390], [18.52, 10390],
           [18.54, 10390], [18.56, 10390], [18.59, 10390], [18.61, 10390], [18.63, 10390], [18.65, 10390], [18.67, 10390], [18.69, 10390],
           [18.72, 10390], [18.74, 10390], [18.77, 10390], [18.79, 10390], [18.81, 10390], [18.98, 10390], [18.98, 10390], [18.99, 10390],
           [18.99, 10390], [18.99, 10390], [18.99, 10390], [18.99, 10390], [18.99, 10390], [19, 10390], [19.03, 10390], [19.04, 10390],
           [19.06, 10390], [19.08, 10390], [19.11, 10390], [19.12, 10390], [19.14, 10390], [19.16, 10390], [19.18, 10390], [19.2, 10390],
           [19.22, 10390], [19.24, 10390], [19.26, 10390], [19.28, 10390], [19.31, 10390], [19.32, 10390], [19.35, 10390], [19.37, 10390],
           [19.39, 10390], [19.41, 10390], [19.44, 10390], [19.46, 10390], [19.48, 10390], [19.5, 10390], [19.52, 10390], [19.54, 10390],
           [19.57, 10390], [19.59, 10390], [19.62, 10390], [19.64, 10390], [19.96, 10390], [19.98, 10390], [20, 10390], [20.02, 10390],
           [20.04, 10390], [20.06, 10390], [20.08, 10390], [20.1, 10390], [20.13, 10390], [20.14, 10390], [20.16, 10390], [20.18, 10390],
           [20.2, 10390], [20.22, 10390], [20.24, 10390], [20.26, 10390], [20.29, 10390], [20.31, 10390], [20.34, 10390], [20.36, 10390],
           [20.39, 10390], [20.41, 10390], [20.43, 10390], [20.47, 10390], [20.51, 10390], [37.04, -4], [37.04, -4], [37.05, -4],
           [37.08, -4], [37.1, -4], [37.12, -4], [37.15, -4], [37.16, -4], [37.2, -4], [37.23, -4], [37.26, -4],
           [37.29, -4], [37.33, -4], [37.37, -4], [37.43, -4]]
---

## Plain-language summary
The second ROSAT all-sky survey catalogue (2RXS) gives, for each X-ray source, when it was observed, twice: as a reading of the satellite's clock and as a date in Universal Time. The two agree to a few seconds in most rows. For observations between 10 December 1990 and 18 February 1991 the date is 2 hours 53 minutes later than the clock reading gives. The clock reading is the one to use.

## What the rows hold
The columns of the HEASARC table are clock_time and clock_end_time (seconds) and time and end_time (dates). The FITS headers of ROSAT data give the clock zero as MJDREFI = 48043 and MJDREFF = 0.879745, that is 1990 June 1, 21:06:50 UT. Call Z = 48043.879745 + clock/86400 the "clock form".

| Dates | Date minus Z |
|---|---|
| clock outside 16,579,678 to 22,571,989 s | -4.1 to 0.0 s |
| clock inside that window | +10,390 s, so that date = 48044.0 + clock/86400 |

No date falls between the two groups, and no date inside the window is unshifted. Of 135,118 rows, 27,097 have a shifted start, 40,425 a shifted end, and 41,225 at least one of the two. In 14,928 rows one date is shifted and the other is not, so end minus start is wrong by 10,390 s (too long in 14,128, too short in 800).

The authors' table at VizieR holds the same clock readings and dates in the 20 rows compared, 10 of them affected.

**Example.** 2RXS J115212.0+000638 starts on 1990-12-11 at 05:59:58 in the date column. Its clock reading gives 03:06:48 UT.

## Which side is right
- **Clock calibration.** HEASARC serves a table of 47 pairs of clock reading and UT, compiled by the ROSAT guest observer facility from a memo of P. Predehl (1992). From June 1990 to December 1991, UT differs from the clock form by -4.4 to 0.3 s (for points after the clock reset of January 1991, with the 20,606,971 s the memo adds, as the catalogue's readings do). The memo gives the first of its relations as holding to 25 January 1991. The affected window begins 125 s after the last point listed for 1990 and ends 55,424 s before the first point listed for 1991.
- **Event files.** The headers of two survey event files in the HEASARC archive (rs932524n00 and rs931306n00) give a start or end date for two clock readings inside the window. Both follow the clock form to 2 s.
- **Earlier survey catalogue.** The faint source part of 1RXS gives end dates to 0.01 d. Among 18,964 sources within 30 arcsec whose 2RXS end date is shifted, 7,733 have a 1RXS end date within 0.011 d of the clock form and 39 within 0.011 d of the served 2RXS date. Of the other 11,192, 10,527 are earlier than the clock form. Among the 46,940 matched sources with an unshifted end date, 14,713 agree to 0.011 d, so the comparison is informative for a part of the rows only.

## How to correct
MJD = 48043.879745 + clock_time/86400 for the start, and the same with clock_end_time for the end. This is right to a few seconds. The calibration memo's relation, 48043.879749 + clock (1 - 8.86e-8)/86400, differs from it by 1.2 to 1.7 s in the window. The affected rows can be selected with clock between 16579678 and 22571989.

## Who this matters for
Anyone matching a survey exposure in time with other data: orbital phases of binaries with periods of hours, comparison with simultaneous observations, or light curves built from the start and end columns.

## How it was found, and limits
A written rule for a wider comparison of catalogue columns was run first, on 40,000 rows of this table, and did not count this case. The full count over all 135,118 rows given here was made after that run.

- We do not know why the window differs. The catalogue article, the HEASARC help page and the ROSAT problem notes we read do not mention it.
- The event lists of the window were not used to reprocess any source; two file headers were read.
- The 2RXS light curves, spectra and other products were not looked at.
- The other ROSAT source catalogues were used only as stated.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
