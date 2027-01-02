---
id: vizier-unit-labels-eight-tables
name: "8 VizieR Tables with a Unit Label That Does Not Fit the Numbers"
short_description: "How to convert periods, parallaxes, temperatures, radii and distances in eight catalogue tables"
claim: "In eight VizieR tables, as served by the IDIA mirror on 2027-01-02, the unit label of at least one column does not fit its numbers. Periods labelled days are hours, parallaxes labelled arcsec or mas are in units a thousand times smaller, temperatures labelled K are thousands of K, radii labelled 10^15 cm are astronomical units, luminosities labelled erg/s are solar luminosities, and distances labelled kpc are parsecs."
claim_type: correction
kind: correction
batch_count: 8
uat:
  - "Astronomy databases"
  - "Catalogs"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "J/A+A/684/A124"
  - "J/ApJS/229/30"
  - "J/AJ/158/73"
  - "J/AJ/158/87"
  - "J/AJ/163/178"
  - "J/AJ/156/264"
  - "J/ApJ/887/169"
  - "J/ApJ/897/74"
summary_rows:
  - label: "Tables"
    value: "8"
    dim: "read at one mirror on 2 January 2027"
  - label: "Label in the journal's file too"
    value: "5 of 8"
    dim: "so VizieR repeats it"
  - label: "Factor in the column description"
    value: "1 of 8"
    dim: "J/ApJ/897/74: only the unit field lacks it"
reproduce:
  command: "python3 findings/code/vizier-unit-labels-eight-tables/check.py"
  files:
    - path: findings/code/vizier-unit-labels-eight-tables/check.py
      label: "Reads the served labels and rows, tests each label, and compares the numbers with the saved printed, source and Gaia values, offline (Python standard library)"
    - path: findings/code/vizier-unit-labels-eight-tables/served_labels.csv
      label: "Unit and description VizieR gave for each column, with the time read"
    - path: findings/code/vizier-unit-labels-eight-tables/served_AA_684_A124.csv
      label: "J/A+A/684/A124: 150 rows with a period"
    - path: findings/code/vizier-unit-labels-eight-tables/served_AJ_158_87_table7.csv
      label: "J/AJ/158/87 table7: all 75 rows"
    - path: findings/code/vizier-unit-labels-eight-tables/served_AJ_163_178_table1.csv
      label: "J/AJ/163/178 table1: all 338 rows"
    - path: findings/code/vizier-unit-labels-eight-tables/served_AJ_156_264_table2.csv
      label: "J/AJ/156/264 table2: all 1,189 rows"
    - path: findings/code/vizier-unit-labels-eight-tables/served_AJ_158_73_catalog.csv
      label: "J/AJ/158/73: all 70 rows"
    - path: findings/code/vizier-unit-labels-eight-tables/served_ApJS_229_30_catalog.csv
      label: "J/ApJS/229/30: 506 of its rows"
    - path: findings/code/vizier-unit-labels-eight-tables/served_ApJ_887_169_table3.csv
      label: "J/ApJ/887/169 table3: all 21 rows"
    - path: findings/code/vizier-unit-labels-eight-tables/served_ApJ_897_74_ysos.csv
      label: "J/ApJ/897/74 ysos: all 49 rows"
    - path: findings/code/vizier-unit-labels-eight-tables/cells.csv
      label: "Printed values, by table and row"
    - path: findings/code/vizier-unit-labels-eight-tables/label_only_cells.csv
      label: "Values in the authors' or journal's source files"
    - path: findings/code/vizier-unit-labels-eight-tables/kepler.csv
      label: "500 distances in the NASA Exoplanet Archive"
    - path: findings/code/vizier-unit-labels-eight-tables/gaia.csv
      label: "Gaia DR4 values for 52 stars of J/AJ/158/73"
  data_inputs: "VizieR (vizier.idia.ac.za, read 2027-01-01 and 2027-01-02), arXiv versions of the papers, LMXBwebcat_latest.csv, journal data files, NASA Exoplanet Archive, Gaia DR4"
credit:
  observed_by: "The authors of the eight catalogues"
  measured_by: "The same authors"
  found_by: "Tim Swanson (@collectrix)"
data:
  survey: "VizieR"
  release: "as served by the IDIA mirror on 2027-01-02"
  usage_rules: "This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France."
known_check:
  date: "2027-01-02"
  sources:
    - "Skydex index, searched for the table numbers"
    - "arXiv and Zenodo; DataCite and one web search for J/A+A/684/A124; one web search for J/ApJS/229/30"
    - "NASA ADS, 2027-01-02, judged mostly from titles and abstracts"
  result: "We found no note of these labels. Mathur et al. 2018 (ApJS 234, 43) is an erratum to the paper of J/ApJS/229/30. We opened its sample data file, and saw its text only as an automated summary of the web page. An ADS full-text search of it found no distance-unit words. The CDS server in Strasbourg and catalogue change logs were not read."
reported_to: "not yet"
---

## Plain-language summary
Catalogue tables state a unit for each column, and programs that read them trust it. In eight tables the stated unit does not match the numbers. Using the label as it stands gives results that are wrong by a factor of 24, of a thousand, or far more. The columns listed here can be used once converted.

## What to do

| Table and column | Label | The numbers are | To get the labelled unit |
|---|---|---|---|
| J/A+A/684/A124, Period | d | hours | divide by 24 |
| J/AJ/158/87 table7, plx | arcsec | mas | divide by 1000 |
| J/AJ/163/178 table1, plx and e_plx | arcsec | mas | divide by 1000 |
| J/AJ/156/264 table2, plxspec and its errors | arcsec | mas | divide by 1000 |
| J/AJ/158/73, Plx, pmRA, pmDE and their errors | mas; mas/yr | microarcsec; microarcsec/yr | divide by 1000 |
| J/ApJS/229/30, Dist, E_Dist, e_Dist | kpc | pc | divide by 1000 |
| J/ApJ/887/169 table3, Teff; Rph; Lbol, with their errors | K; 10^15 cm; erg/s (10^-7 W) | thousands of K; AU; solar luminosities | multiply Teff by 1000, Rph by 0.01496, Lbol by 3.828e33 |
| J/ApJ/897/74 ysos, Teff; Mdisk, Menv/dt, with their errors | K; Msun, Msun/yr | 1000 K; 0.001 Msun, 0.001 Msun/yr | multiply by 1000; divide by 1000. The column descriptions already give these factors; only the unit field lacks them |

## How each was checked
- **The label itself.** Read as arcsec, all 73 parallaxes in J/AJ/158/87, all 338 in J/AJ/163/178 and 1,114 of 1,189 in J/AJ/156/264 would put the star nearer than Proxima Centauri. Read as days, 28 of 44 periods in J/A+A/684/A124 would need an unseen mass above 20 suns; read as hours, none does.
- **Printed tables.** J/AJ/158/87, 163/178, 156/264 and J/ApJ/887/169 match the printed rows, which state the other unit (63, 12, 12 and 21 rows). In J/ApJ/887/169, radius, temperature and luminosity fit one black body to within 30 per cent in the units given here.
- **Source files.** J/A+A/684/A124 (150 rows), J/AJ/158/73 (70) and J/ApJ/897/74 (49) match files or printed tables that give the other unit.
- **J/ApJS/229/30.** 500 of 500 sampled distances equal the NASA Exoplanet Archive's values in parsecs. Six printed values are 1000 times smaller, in kpc.
- **Gaia DR4.** In J/AJ/158/73 the parallaxes are 1049 times DR4's in mas (48 stars) and the motions 989 times (52 stars).

## Where the labels come from
For J/AJ/156/264, 158/87, 163/178 and J/ApJ/887/169 (Teff) the journal's machine-readable file shows the same label. So does the sample data file of the erratum for J/ApJS/229/30 (Mathur et al. 2018), which we opened; we did not read the erratum itself in full. VizieR repeats those five labels. We do not know where the label in J/A+A/684/A124 arose.

## Limits
- All tables were read at one mirror, vizier.idia.ac.za, on 2 January 2027. The main VizieR server could not be reached that day, so a label may already differ there.
- These came from a screen of column ranges for impossible values. It is no audit of VizieR and gives no error rate.
- Other columns of these tables were not checked, and some may need care too. In J/AJ/156/264 the star density, rhoiso, is labelled g/cm3 but appears to be in solar units; it is not counted or converted here. The column plx in that table is correctly labelled mas.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
