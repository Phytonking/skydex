---
id: jodrell-glitch-table-rows
name: "Jodrell Bank glitch table: 21 rows that differ from the paper they name"
short_description: "Epochs, sizes and errors of pulsar glitches to check before using them"
claim: "Of 737 rows of the Jodrell Bank pulsar glitch table read on 2027-01-02, 576 could be set against the arXiv source of the paper named first in the row. 532 agree, 23 are ambiguous and 21 differ: 9 in an epoch, a fractional size dF/F or a second value dF1/F1, and 12 in a quoted error only. Three further rows, seen before the comparison rule was written, are listed apart and not counted."
claim_type: audit
kind: literature-correction
batch_count: 21
uat:
  - "Pulsars"
  - "Astronomy databases"
  - "Catalogs"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-02"
identifiers:
  - "Jodrell Bank pulsar glitch table"
summary_rows:
  - label: "Rows compared with the paper named first"
    value: "576 of 737"
    dim: "532 agree, 23 ambiguous"
  - label: "Rows that differ"
    value: "21"
    dim: "9 in a value, 12 in an error only"
  - label: "ATNF glitch table on the same 21"
    value: "11 with the paper"
    dim: "4 as Jodrell, 1 later paper, 5 no entry"
reproduce:
  command: "python3 findings/code/jodrell-glitch-table-rows/check.py"
  files:
    - path: findings/code/jodrell-glitch-table-rows/wrong.csv
      label: "The 21 rows: table value, paper value, arXiv version, ATNF state"
    - path: findings/code/jodrell-glitch-table-rows/seen_before.csv
      label: "Three rows seen before the rule, not counted"
    - path: findings/code/jodrell-glitch-table-rows/status.csv
      label: "Status of all 737 rows"
    - path: findings/code/jodrell-glitch-table-rows/check.py
      label: "Recomputes the counts (Python standard library)"
    - path: findings/code/jodrell-glitch-table-rows/chart.csv
      label: "Quoted errors, table against paper"
  data_inputs: "Jodrell Bank glitch table web page and ATNF glitch table, read 2027-01-02; arXiv source of the papers, versions listed per row"
credit:
  observed_by: "Jodrell Bank Observatory and the observatories of the cited papers"
  measured_by: "The authors of the cited papers"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Jodrell Bank pulsar glitch table"
  release: "Web page as read 2027-01-02"
  usage_rules: "Table maintained by Jodrell Bank Observatory; cite Espinoza et al. (2011) and the original papers."
known_check:
  date: "2027-01-02"
  sources:
    - "The table's web page"
    - "ATNF glitch table"
    - "Crossref records of the papers and title searches for errata"
    - "arXiv and Zenodo searches for comparisons or corrections of the table"
    - "Skydex findings index"
  result: "We found no earlier report of these 21 differences. For 11 of them the ATNF glitch table already has values from the named paper or a later one."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/jodrell-glitch-table-rows/chart.csv", "x": "paper_error", "y": ["table_error"], "line": ["equal"], "log": "xy"}
    mode: "scatter"
    x_label: "Error in the paper"
    y_label: "Error in the table"
    x_log: true
    y_log: true
    series:
      - label: "Error in the table"
        style: points
        points:
          [[0.03, 0.3], [0.79, 0.08], [5.1, 0.5], [0.3, 3], [1.1, 0.1], [0.7, 7], [1.3, 13], [15, 0.2],
           [8.4, 0.8], [1.2, 0.1], [4, 0.4]]
      - label: "Table equals paper"
        style: line
        points:
          [[0.03, 0.03], [15, 15]]
---

## Plain-language summary

A pulsar glitch is a sudden jump in a neutron star's spin, and the Jodrell Bank table is a standard list of them, kept up from many papers. We set its rows against the papers they name: nearly all agree, and the 21 below are worth checking before use. We read only the arXiv versions of the papers, and some of the differences may be deliberate choices by the table's keepers.

## Method

A rule fixed which values to compare (epoch, dF/F and error in 1e-9, dF1/F1 and error in 1e-3) and what counts as agreement, before further rows were read. Only the paper named first was used, as arXiv source. Published versions were not opened, so a correction made in a journal after the arXiv text would not show. Not compared: 78 rows whose paper we could not open or parse, 69 marked as the table's own, 8 with several models and 3 "based on".

## Rows that differ in an epoch, size or second value

| Row | Pulsar, table MJD | Table | Paper | arXiv read |
|---:|---|---|---|---|
| 213 | J0834-4159, 53415 | dF/F 102.7(1) | 1.85(4); 102.7 is J0742-2822 in the same paper | 1211.2035v1 |
| 278 | J1320-5359, 56354 | epoch 56354 | 56534(10) | 2109.07612v1, v2 |
| 350 | J1452-6036, 55055.22 | dF1/F1 0.19 | 2.37(20) | 1211.2035v1 |
| 554 | J1833-1034, 54169 | dF1/F1 1.4(2) | 0.014(2) | 1205.6264v1 |
| 555 | J1833-1034, 54423 | dF1/F1 4.0(3) | 0.040(3) | 1205.6264v1 |
| 556 | J1833-1034, 54750 | dF1/F1 -7.7(2) | -0.077(2) | 1205.6264v1 |
| 557 | J1833-1034, 55142 | dF1/F1 -9.9(2) | -0.099(2) | 1205.6264v1 |
| 560 | J1836-1008, 58920 | 58920, dF/F 4702(11) | 58950, 32.8(9); the table's pair is J1803-2137 | 2404.02051v1 |
| 571 | J1837-0604, 56910 | epoch 56910 | 59610 | 2404.02051v1 |

For rows 554 to 557 the paper gives dF1/F1 in units of 1e-5, in its table header, abstract and text.

## Rows that differ in an error only

| Row | Pulsar, MJD | Error of | Table | Paper | arXiv read |
|---:|---|---|---:|---:|---|
| 197 | J0835-4510, 48550 | dF/F | 0.3 | 0.03 | 2007.02921v1, v3 |
| 216 | J0900-3144, 59942.4 | dF1/F1 | 0.08 | 0.79 | 2511.11336v1 |
| 223 | J1016-5857, 52549 | dF/F | 0.5 | 5.1 | 1211.2035v1 |
| 256 | J1105-6107, 50610 | dF/F | 3 | 0.3 | astro-ph/0005561v1 |
| 274 | J1301-6305, 51923 | dF1/F1 | 0.1 | 1.1 | 1211.2035v1 |
| 282 | J1341-6220, 48453 | dF/F | 7 | 0.7 | astro-ph/0005561v1 |
| 284 | J1341-6220, 49134 | dF/F | 13 | 1.3 | astro-ph/0005561v1 |
| 297 | J1341-6220, 52788 | dF/F | 0.2 | 15.0 | 1211.2035v1 |
| 300 | J1341-6220, 54128 | dF/F | 0.8 | 8.4 | 1211.2035v1 |
| 390 | J1709-4429, 52716 | dF1/F1 | 0.1 | 1.2 | 1211.2035v1 |
| 480 | J1801-2451, 56979 | dF/F | 0.4 | 4 | 2111.06835v1 |
| 723 | J2229+6114, 56362 | dF/F | 0.0 | 0.9 | 2111.06835v1 |

Where Yu et al. give two errors, the second, which includes the epoch uncertainty, is listed; the table matches neither.

## Seen before the rule, not counted

J1420-6048 at MJD 58555 (the paper has dF/F 1480, the table 2777), J1709-4429 at 56339 (2964, table 2694) and J1801-2304 at 57586.2 (96.6, table 48.67).

## ATNF glitch table

It has the paper's values for 11 of the 21: for the Yu rows with the first, statistical error, for 282 and 284 the paper's other fit, and for 350 a second value from a later paper. It has the Jodrell numbers for rows 554 to 557, only a later paper's values for row 480, and no entry for 197, 216, 256, 560 and 571.

## Limits

A match with a paper does not make a value right, and a difference can be a deliberate choice by the table's keepers that the row does not state. A corrigendum to the paper behind row 197 (A&A 649, C2) exists and was not opened. Decay terms and epoch errors were not compared.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
