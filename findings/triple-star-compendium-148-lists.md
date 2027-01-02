---
id: triple-star-compendium-148-lists
name: "Triple Star Compendium: 148 lists of triple stars compared"
short_description: "A guide to triple stars and to 148 lists of them: 223,147 systems, of which 6,205 count as confirmed"
claim: "We gathered 148 lists of triple and larger star systems by other authors, with 223,147 different systems. By our reading of their sources 6,205 are confirmed and 434 are disputed. One list holds 63% of the systems, about 92% of the systems are in a list made from Gaia, and we know of only six lists that searched every star of a stated sample."
claim_type: comparison of published lists
kind: multiple-star
uat:
  - Trinary stars
  - Multiple stars
  - Catalogs
moving: false
discoverer: "Andrew Roberts (@andrewroberts1137)"
discovered_date: "2027-01-02"
viewer: data-plot
identifiers: ["doi:10.5281/zenodo.25894918", "doi:10.5281/zenodo.25623995"]
summary_rows:
  - label: "Lists by other authors"
    value: "148"
    dim: "223,147 different systems, counted on 2 January 2027"
  - label: "Confirmed, by our reading"
    value: "6,205"
    dim: "6,023 of them in the Multiple Star Catalog"
  - label: "Largest list"
    value: "141,254 systems (63%)"
    dim: "Dindar 2026, doi:10.5281/zenodo.25067373"
  - label: "Four stars or more"
    value: "4,995 systems"
  - label: "Searched every star of a stated sample"
    value: "6 of 148"
  - label: "Our classification"
    value: "six families, nine orbit classes"
    dim: "used for our own candidates"
reproduce:
  command: null
  files:
    - path: findings/code/triple-star-compendium-148-lists/chart_list_sizes.csv
      label: The numbers in the chart
    - path: findings/code/triple-star-compendium-148-lists/lists_by_others_148.csv
      label: "The 148 lists: authors, links, how found, number of systems"
  repo: "https://doi.org/10.5281/zenodo.25894918"
  data_inputs: "Published lists, linked in the table (one, a collection of single reports, has no link). The compendium (Version 2.1, 105 pages), a seven-page summary and the tables are at doi:10.5281/zenodo.25894918."
credit:
  observed_by: "The authors and surveys of each list, named in the table"
  measured_by: "Lists gathered, compared and counted by Claude (Anthropic) under the direction of Andrew Roberts"
  found_by: "The systems were found by the authors of the 148 lists. Comparison and classification: Andrew Roberts, with AI systems (see Discussion), building on Tokovinin 2021 (arXiv:2109.09118) and the Multiple Star Catalog of Merle and Tokovinin 2026 (arXiv:2612.15874)."
data:
  survey: "Published lists of triple and larger star systems"
  release: "Our database of 2 January 2027"
  usage_rules: "The table gives counts, descriptions and links only, and no systems of those lists. Table: CC BY 4.0."
known_check:
  date: "2027-01-02"
  sources: ["Multiple Star Catalog (Merle and Tokovinin 2026)", "the 148 lists", "Skydex, copy of 2027-01-02 14:06 UTC"]
  result: "The best-proven collection is the Multiple Star Catalog, with 6,080 reliable systems judged by hand; our table counts 6,567 of its entries, because it also keeps the possible ones. A few published lists could not be loaded, and SIMBAD was not searched. A word search of Skydex showed no other entry that compares lists of triple stars."
reported_to: "Zenodo doi:10.5281/zenodo.25894918 (2027-01-02, not peer reviewed)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/triple-star-compendium-148-lists/chart_list_sizes.csv", "x": "rank", "y": ["systems"], "by": "made_from", "log": "xy"}
    mode: "scatter"
    x_label: "Rank of the list by size"
    y_label: "Systems in the list"
    x_log: true
    y_log: true
    series:
      - label: "Gaia"
        style: points
        points:
          [[1, 141254], [2, 16986], [3, 16223], [4, 14791], [5, 9767], [7, 7076], [9, 5312], [10, 3115],
           [11, 2581], [13, 1786], [14, 1686], [17, 956], [18, 924], [21, 580], [22, 545], [23, 530],
           [24, 492], [28, 403], [29, 392], [32, 339], [33, 272], [34, 262], [36, 239], [51, 120],
           [54, 96], [57, 95], [58, 88], [62, 80], [65, 55], [69, 47], [72, 37], [85, 25],
           [100, 14], [103, 13], [123, 7], [131, 5], [146, 2]]
      - label: "Spectra"
        style: points
        points:
          [[6, 8754], [12, 1902], [19, 832], [50, 128], [89, 23], [99, 14], [102, 13], [105, 12],
           [108, 11], [115, 8], [132, 5], [145, 2], [147, 2]]
      - label: "Catalogs and follow-up by hand"
        style: points
        points:
          [[8, 6567], [20, 799], [27, 404], [31, 361], [60, 82], [61, 81], [64, 56], [68, 49],
           [70, 41], [74, 35], [76, 32], [77, 28], [79, 27], [82, 26], [83, 25], [86, 24],
           [88, 23], [97, 15], [98, 14], [101, 14], [104, 13], [107, 11], [110, 9], [112, 9],
           [113, 9], [114, 9], [124, 6], [127, 6], [133, 5], [135, 4], [136, 4], [137, 4],
           [138, 4], [139, 4]]
      - label: "Late and early eclipses"
        style: points
        points:
          [[15, 1668], [16, 992], [25, 476], [26, 411], [30, 371], [35, 243], [37, 239], [38, 230],
           [40, 210], [43, 186], [44, 168], [48, 135], [49, 131], [56, 95], [71, 39], [78, 28],
           [81, 26], [87, 23], [92, 20], [94, 19], [95, 16], [118, 8], [125, 6], [134, 4],
           [141, 3], [142, 3], [144, 2], [148, 2]]
      - label: "More than one set of eclipses"
        style: points
        points:
          [[39, 224], [41, 203], [46, 146], [47, 141], [52, 101], [53, 96], [66, 52], [67, 51],
           [109, 10], [111, 9], [116, 8], [119, 8], [120, 8], [121, 7], [122, 7], [128, 6],
           [129, 6], [140, 4], [143, 3]]
      - label: "Single papers, images and others"
        style: points
        points:
          [[42, 191], [45, 164], [55, 95], [59, 83], [63, 73], [73, 37], [75, 35], [80, 27],
           [84, 25], [90, 23], [91, 22], [93, 19], [96, 16], [106, 12], [117, 8], [126, 6],
           [130, 5]]
---

## Plain-language summary
More than 200,000 star systems are now listed as triple or larger, but only a few thousand are well proven. This guide shows which lists exist, what each can and cannot tell, and what kinds of triple stars there are.

## Introduction
Most triples are a close pair with a third star farther out. Gaia DR4 has brought a flood of new lists, made in very different ways, so a count of "known triples" says little until one knows how each was made.

## Methods
We loaded 148 lists into one database, matched their systems, and read for each list what its source claims. Systems count as confirmed only if the source, or the Multiple Star Catalog, supports that. The chart shows the size of each list as published in our table; the lists overlap, so the sizes add up to more than 223,147. A second Claude session, which had not built the database, checked 142 of the 148 lists against their source tables or papers, with 60 random rows of each or all rows of a shorter list. For three of them it checked only the confirmed systems.

## Results
Dindar's table holds 141,254 systems. The other 147 lists together hold 94,796, and 81,893 of these are not in Dindar's table. The compendium also sorts our own 12,575 candidates into six families (Giant, Tight compact, Touching pair, Hot, Loose compact, Wide; 339 lack the data for one) and, where both periods are measured, into nine orbit classes.

## Discussion
The families are useful labels, not proven natural groups. Almost none of the lists can say how common triples are, and agreement between lists that use the same Gaia data is not independent proof. Our reading of the sources may contain errors: of 300 confirmed systems drawn at random, one was wrong against its source (95% range 0.01 to 1.8%), and it is corrected. This leaves out 17 of them that a newer source doubts or that their own paper calls candidates. That tests our copy of the lists, not whether a candidate is a triple. Errors in the lists themselves are likely to remain; Chapter 2 of the compendium gives an example. Authors who see one in the table are welcome to post a follow-up. Spectra of systems drawn by lot from the large lists could help show how many are real.

All our astronomy papers are listed in [Read Me First](https://doi.org/10.5281/zenodo.25729698) (10.5281/zenodo.25729698).

The text was drafted by Claude (Anthropic) under the Author's direction; the Author selected the research questions, proposed the contents for the paper, reviewed the drafts and approved the release. The Author highlights his limited role in composing the text and the underlying calculations, but accepts full responsibility for any inaccuracies. Claude also searched the archives, built the tables and the database, ran the tests and drew the figures. ChatGPT (OpenAI) built the mass model and the selection script of the TESS catalog, judged measurements behind the candidates and reviewed drafts. Gemini (Google) reviewed drafts of Version 1. No AI system is an Author. Not peer reviewed. Citing the work of Andrei Tokovinin and Thibault Merle does not imply that they endorse this one.

## Corrections
- 2027-01-02: added the link to the list of our papers. Nothing else has changed.
