---
id: forty-quadruple-star-candidates-tess-gaia-dr4
name: "Second close pairs in 40 candidate triple stars"
batch_count: 40
short_description: "Forty triple-star candidates seem to hide a second close pair, so each may hold four stars instead of three"
claim: "In 40 systems of our lists of candidate triples, TESS or Gaia DR4 data show signs of a second close pair with its own period (in TIC 58723953 the listed period is a longer orbit, so the count of four stars is less sure). For 36 we found no earlier report of the second pair. A mutual orbit is well supported in TIC 430958353 (about 187 days) and TIC 134419848 (about 744 days). In triples from the lists of others, 601 more systems are candidates for four or more stars; 95 of them had been reported or suspected before."
claim_type: new candidates
kind: multiple-star
uat:
  - Multiple stars
  - Eclipsing binary stars
  - Trinary stars
moving: false
discoverer: "Andrew Roberts (@andrewroberts1137)"
discovered_date: "2027-01-01"
viewer: data-plot
coords:
  ra_deg: 334.37446
  dec_deg: 51.59108
  epoch_mjd: null
identifiers: ["TIC 430958353", "Gaia DR4 2001157140179023360", "TIC 134419848", "Gaia DR4 5405206240252931968", "doi:10.5281/zenodo.25844373"]
summary_rows:
  - label: "Second close pair, our own lists"
    value: "40"
    dim: "two to five may be chance"
  - label: "No earlier report of the second pair"
    value: "36 of 40"
  - label: "Mutual orbit"
    value: "2 well supported, 3 supported, 28 likely, 7 open"
  - label: "TIC 430958353"
    value: "pairs of 1.106 d and 9.788 d, long orbit about 187 d"
  - label: "Lists of others"
    value: "601 systems to follow up"
    dim: "95 reported or suspected before"
reproduce:
  command: "python3 findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/quad_orbit.py"
  files:
    - path: findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/chart_tic430958353.csv
      label: The numbers in the chart
    - path: findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/quad_orbit.py
      label: "Fits the long orbit of TIC 430958353 and writes the numbers of the chart"
    - path: findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/our_own_lists.csv
      label: "The 40 systems, 7 that probably have four stars and 3 doubtful ones"
    - path: findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/mutual_orbit_eclipse_times.csv
      label: "Eclipse times behind the mutual orbits"
    - path: findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/mutual_orbit_speeds.csv
      label: "Gaia DR4 speeds behind the mutual orbits"
    - path: findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/mutual_orbit_tests.csv
      label: "Tests of the mutual orbits"
    - path: findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/wider_search_tess.csv
      label: "Lists of others: 141 TESS candidates with the verdict on each; 94 count"
    - path: findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/wider_search_gaia.csv
      label: "Lists of others: 508 systems from Gaia's tables"
  repo: "https://doi.org/10.5281/zenodo.25844373"
  data_inputs: "TESS light curves and images (MAST); Gaia DR4 speeds, light curves and orbit tables; OGLE-IV light curves for TIC 134419848."
credit:
  observed_by: "NASA TESS; ESA Gaia (DPAC); OGLE"
  measured_by: "Claude (Anthropic) under the direction of Andrew Roberts; each of the 40 measured twice, with separate code"
  found_by: "Andrew Roberts, with AI systems (see Discussion). The triples of the wider search come from Dindar, Tokovinin (Multiple Star Catalog), Shariat et al., Nagarajan and El-Badry, the Gaia Collaboration, GitHub user Zer0codestuff and others, named for each system in the tables."
data:
  survey: "TESS, Gaia, OGLE"
  release: "TESS public light curves to December 2026; Gaia DR4; OGLE-IV"
  usage_rules: "Public data. Gaia data under ESA terms, with credit to ESA/Gaia/DPAC. Our tables: CC BY 4.0."
known_check:
  date: "2027-01-02"
  sources: ["Twenty lists of quadruple, doubly eclipsing and unusual triple stars, among them Kostov et al., Zasche et al., Vaessen and van Roestel", "Multiple Star Catalog", "VSX", "arXiv", "about 25 Zenodo records", "Skydex, copy of 2027-01-02 01:56 UTC, by Gaia and TIC number"]
  result: "No earlier report of the second pair in 36 of the 40. In three others both periods were already in Gaia's lists, and the second period of TIC 612192146 belongs to the planet candidate TOI-2614.01, though a pair of stars is more likely; the older Skydex entry gaia-dr4-active-tois-multiplicity-triage (25 December 2026) gives both periods of this star. SIMBAD and VizieR were out of service and were not searched, and one recent Zenodo list (doi:10.5281/zenodo.25825693) is closed."
reported_to: "Zenodo doi:10.5281/zenodo.25844373 (2027-01-01, not peer reviewed)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/forty-quadruple-star-candidates-tess-gaia-dr4/chart_tic430958353.csv", "x": "orbit_phase", "y": ["measured_delay_min"], "line": ["orbit_for_this_pair_min", "other_pair_from_speeds_min"], "err": "error_min"}
    mode: "scatter"
    x_label: "Phase of the 187-day orbit"
    y_label: "TIC 430958353: eclipses late by (minutes)"
    series:
      - label: "1.106-day pair, measured"
        style: points
        points:
          [[0.7977, -4.915, 0.64], [0.8244, -5.408, 0.64], [0.8511, -5.727, 0.64], [0.8778, -5.39, 0.64], [0.9045, -4.856, 0.64], [0.9282, -5.093, 0.64], [0.9549, -3.239, 0.64], [0.9786, -3.506, 0.64],
           [0.0409, -1.2, 0.64], [0.0676, 0.068, 0.64], [0.7184, -3.062, 0.64], [0.748, -4.034, 0.64], [0.7747, -4.679, 0.64], [0.8014, -5.005, 0.64], [0.8281, -4.62, 0.64], [0.8577, -5.36, 0.64],
           [0.8815, -5.161, 0.64], [0.9852, -3.267, 0.64], [0.7384, -3.926, 0.64], [0.7651, -4.401, 0.64], [0.7917, -4.858, 0.64], [0.8155, -5.388, 0.64], [0.8421, -5.465, 0.64], [0.8718, -4.873, 0.64],
           [0.8985, -5.217, 0.64], [0.9548, -4, 0.64], [0.9815, -3.341, 0.64]]
      - label: "1.106-day pair, orbit"
        style: line
        points:
          [[0, -2.574], [0.02, -1.866], [0.06, -0.426], [0.07, -0.075], [0.09, 0.605], [0.1, 0.93], [0.11, 1.245], [0.12, 1.547],
           [0.13, 1.836], [0.14, 2.112], [0.15, 2.373], [0.16, 2.62], [0.17, 2.852], [0.18, 3.069], [0.19, 3.27], [0.2, 3.456],
           [0.21, 3.626], [0.22, 3.781], [0.23, 3.92], [0.24, 4.043], [0.25, 4.152], [0.26, 4.244], [0.27, 4.322], [0.28, 4.385],
           [0.29, 4.433], [0.3, 4.466], [0.31, 4.485], [0.32, 4.49], [0.33, 4.481], [0.34, 4.459], [0.35, 4.423], [0.36, 4.373],
           [0.37, 4.311], [0.38, 4.237], [0.39, 4.149], [0.4, 4.05], [0.41, 3.939], [0.42, 3.816], [0.43, 3.683], [0.44, 3.538],
           [0.45, 3.383], [0.46, 3.217], [0.48, 2.856], [0.49, 2.662], [0.5, 2.458], [0.52, 2.027], [0.54, 1.564], [0.55, 1.322],
           [0.57, 0.819], [0.59, 0.295], [0.61, -0.246], [0.68, -2.196], [0.7, -2.741], [0.72, -3.266], [0.74, -3.76], [0.75, -3.992],
           [0.76, -4.213], [0.77, -4.42], [0.78, -4.611], [0.79, -4.786], [0.8, -4.943], [0.81, -5.078], [0.82, -5.192], [0.83, -5.282],
           [0.84, -5.347], [0.85, -5.384], [0.86, -5.394], [0.87, -5.374], [0.88, -5.324], [0.89, -5.243], [0.9, -5.131], [0.91, -4.988],
           [0.92, -4.816], [0.93, -4.615], [0.94, -4.387], [0.95, -4.134], [0.96, -3.857], [0.97, -3.56], [0.98, -3.245], [0.99, -2.915],
           [1, -2.574]]
      - label: "9.788-day pair, from its speeds"
        style: line
        points:
          [[0, 2.485], [0.01, 2.146], [0.05, 0.756], [0.07, 0.072], [0.09, -0.584], [0.1, -0.898], [0.11, -1.202], [0.12, -1.494],
           [0.13, -1.773], [0.14, -2.039], [0.15, -2.292], [0.16, -2.53], [0.17, -2.754], [0.18, -2.963], [0.19, -3.157], [0.2, -3.337],
           [0.21, -3.501], [0.22, -3.65], [0.23, -3.785], [0.24, -3.904], [0.25, -4.008], [0.26, -4.098], [0.27, -4.173], [0.28, -4.234],
           [0.29, -4.28], [0.3, -4.312], [0.31, -4.331], [0.32, -4.335], [0.33, -4.327], [0.34, -4.305], [0.35, -4.27], [0.36, -4.223],
           [0.37, -4.163], [0.38, -4.09], [0.39, -4.006], [0.4, -3.91], [0.41, -3.803], [0.42, -3.685], [0.43, -3.556], [0.44, -3.416],
           [0.45, -3.266], [0.46, -3.106], [0.47, -2.937], [0.48, -2.758], [0.5, -2.374], [0.52, -1.957], [0.54, -1.51], [0.55, -1.276],
           [0.57, -0.791], [0.59, -0.285], [0.61, 0.238], [0.68, 2.12], [0.7, 2.646], [0.72, 3.153], [0.74, 3.63], [0.75, 3.855],
           [0.76, 4.067], [0.77, 4.267], [0.78, 4.452], [0.79, 4.621], [0.8, 4.772], [0.81, 4.903], [0.82, 5.013], [0.83, 5.1],
           [0.84, 5.162], [0.85, 5.199], [0.86, 5.208], [0.87, 5.188], [0.88, 5.14], [0.89, 5.062], [0.9, 4.954], [0.91, 4.816],
           [0.92, 4.65], [0.93, 4.456], [0.94, 4.236], [0.95, 3.991], [0.96, 3.724], [0.97, 3.437], [0.98, 3.133], [0.99, 2.815],
           [1, 2.485]]
---

## Plain-language summary
Some triple stars hide a fourth star. In 40 candidate triples we found signs of a second pair of stars that circle each other closely, and in two of them there is good evidence that the two pairs circle each other.

## Introduction
Systems of two close pairs are laboratories for how stars form together and pull on each other. We started from 12,785 candidate triples of our own lists, most of which have usable TESS light curves. From about 204,000 triples in the lists of others, we searched 43,624 in TESS data and about 194,000 in Gaia's tables. Some of those are also in our own lists. Another 13,295 systems of Dindar (2026) were not searched, because our database had wrongly marked them as four stars already.

## Methods
We took the light changes of the known pair out of the TESS light curves and looked for a second regular signal. Of 561 second signals, most failed a test in the TESS images or looked like spots or pulsation. All 40 systems were measured again with separate code. If two pairs share an orbit, one runs late while the other runs early, and we tested for this with eclipse times and Gaia's speeds.

## Results
In TIC 430958353 the eclipses of the 1.106-day pair run late when Gaia's speeds put the 9.788-day pair on the near side of its long orbit, as they must in a shared orbit. An orbit of about 187 days, taken from the speeds alone, fits the 27 eclipse times far better than a constant period (chi-square 20 against 109; the size of the delay was left free). The curves in the chart come from a fit to speeds and times together. In TIC 134419848 both pairs shift, in opposite directions. In three more systems the evidence is weaker. In 28 more systems a shared orbit is likely, because a companion at the same distance moves along with our star.

In the lists of others TESS shows a further close pair in 94 triples (43 confirmed by a second measurement, 51 likely, none proven to be a bound quadruple; for 22 an earlier source gave the period, or half or twice it). Gaia's tables add up to four or more stars in 508; one system is in both. Most eclipsing pairs in the 508 were known; there the count of stars is new. Of the 601, 95 had been reported or suspected before, 91 of them in tables of [Shariat et al. (2025)](https://doi.org/10.1088/1538-3873/adfb30).

## Discussion
These are candidates, and we made no new observations. In 13 of the 40 the second pair belongs to the companion, not to the star we list (one of these is not certain), and in 15 it may be on either. In seven a shared orbit is open, so chance cases are most likely there. The table here corrects two second periods of the Zenodo paper: 0.428852 days for TIC 1254044416 (not 0.428976) and 0.361170 days for TIC 716213177 (not 0.361182). In TIC 58723953 the listed period is an orbit, not a close pair, so it has four stars only if there is a still longer orbit. In blind reviews by AI, 67 of the 94 TESS systems were supported, and from 120 Gaia systems drawn by lot we estimate 81% for that group. Stricter rules accept far fewer, so this does not measure how many are real. The eclipse times of TIC 430958353 cover only about a third of the orbit. New eclipse times in the uncovered part, and spectra, are the decisive test.

All our astronomy papers are listed in [Read Me First](https://doi.org/10.5281/zenodo.25729698) (10.5281/zenodo.25729698).

The text was drafted by Claude (Anthropic) under the Author's direction; the Author selected the research questions, reviewed the drafts and approved the release. The Author highlights his very limited role in composing the text, but accepts full responsibility for any inaccuracies. Claude also searched the literature and wrote and ran the code. Separate instances of Claude made the second measurements and two blind reviews. ChatGPT (OpenAI) reviewed a draft and wrote a second report with its own analysis, from which the Zenodo paper quotes some results. No AI system is an Author. Not peer reviewed.

## Corrections
- 2027-01-02: added the link to the list of our papers; the title now gives the number in figures, and a topic tag that placed the page under Exoplanets was replaced. No result has changed.
