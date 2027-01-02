---
id: lofar-sharp-images-candidate-hosts
name: "Sharper LOFAR Images Point to Possible Home Galaxies for Radio Sources That Had None Listed"
short_description: "Compact radio parts at 0.3 arcsec that sit on faint Legacy Survey galaxies"
claim: "The LoTSS DR2 host list gives no galaxy for the radio sources studied here. No single galaxy is proved by this work. In 33 of 410 of them, a part seen in the 0.3 arcsec LoTSS-HR images lies within 0.6 arcsec of a Legacy Survey galaxy. About 11 would do so by chance at the same distance from the source centre, and about 6.5 with positions shifted 10 to 26 arcsec. So about two in three of the matches are likely to be real. For 24 of the 33 we found no earlier link between the radio source and that galaxy. Chance matches fall mostly among these, so about 13 to 18 of the 24 are likely to be real."
claim_type: candidate
kind: cross-identification
batch_count: 33
uat:
  - "Radio galaxies"
  - "Extragalactic radio sources"
  - "Active galactic nuclei"
  - "Very long baseline interferometry"
  - "Catalogs"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-02"
identifiers:
  - "LoTSS-HR DR1"
  - "VizieR J/A+A/678/A151"
  - "Legacy Surveys DR10"
summary_rows:
  - label: "Matches in the test sample"
    value: "33 of 410"
    dim: "11.0 expected by chance (largest of 22 trials: 18); 6.5 with shifted positions (largest of 48: 12)"
  - label: "No earlier link found"
    value: "24 of 33"
    dim: "9 were already tied to the radio source in SIMBAD or a published radio-galaxy table"
  - label: "Earlier draws, reported apart"
    value: "22 of 277"
    dim: "8.1 by chance (rotated), 4.6 (shifted); these sources were drawn while the cuts were being set"
  - label: "Control"
    value: "57 of 80"
    dim: "sources with a known DR2 galaxy whose sharp image has a part on it; 44 after our galaxy cuts"
reproduce:
  command: "python3 findings/code/lofar-sharp-images-candidate-hosts/check.py"
  files:
    - path: findings/code/lofar-sharp-images-candidate-hosts/rows.csv
      label: "The 55 matched sources: galaxy position, offset, magnitude, chance, earlier links"
    - path: findings/code/lofar-sharp-images-candidate-hosts/sources.csv
      label: "All 767 sources with the result at each real, shifted and rotated position"
    - path: findings/code/lofar-sharp-images-candidate-hosts/check.py
      label: "Recomputes the counts (Python standard library)"
    - path: findings/code/lofar-sharp-images-candidate-hosts/chart.csv
      label: "Number of matched sources in each chance trial and at the real positions"
  data_inputs: "LoTSS-HR DR1 source and Gaussian catalogues (lofar-surveys.org); LoTSS DR2 host list J/A+A/678/A151 (VizieR, IDIA mirror); Legacy Surveys DR10 tractor catalogue; SIMBAD and NED. Read 2027-01-01 and 2027-01-02"
credit:
  observed_by: "The LOFAR Surveys team (LoTSS and LoTSS-HR); the DESI Legacy Imaging Surveys"
  measured_by: "Timmerman et al. (LoTSS-HR catalogues); Hardcastle et al. 2023 (DR2 host list)"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below. The LoTSS-HR release was pointed out by @cosmos4u."
data:
  survey: "LoTSS-HR DR1; LoTSS DR2; Legacy Surveys DR10"
  release: "As served on 2027-01-02"
  usage_rules: "Public catalogues. Credit the LOFAR Surveys team and the Legacy Surveys."
known_check:
  date: "2027-01-02"
  sources:
    - "LoTSS-HR DR1 page and paper (Timmerman et al. 2027)"
    - "LoTSS DR2 host list"
    - "SIMBAD and NED at each galaxy position"
    - "Published radio-galaxy host tables at VizieR, including DRAGNs (Gordon et al. 2023)"
    - "arXiv, Zenodo, Skydex findings, web search"
  result: "We found no list of host galaxies made from the sharp images. The LoTSS-HR release gives radio images and catalogues only. Nine of the 33 galaxies in the test sample were already linked to the radio source by earlier work. The LoTSS DR1 host table covers a different patch of sky. The PDF of the survey paper could not be opened in full."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/lofar-sharp-images-candidate-hosts/chart.csv", "x": "trial", "y": ["matched"], "by": "kind"}
    mode: "scatter"
    x_label: "Trial number"
    y_label: "Sources matched (of 410)"
    series:
      - label: "Positions shifted by 10 to 26 arcsec"
        style: points
        points:
          [[1, 9], [2, 6], [3, 9], [4, 6], [5, 12], [6, 5], [7, 7], [8, 10],
           [9, 8], [10, 11], [11, 5], [12, 6], [13, 8], [14, 7], [15, 4], [16, 7],
           [17, 5], [18, 2], [19, 4], [20, 3], [21, 12], [22, 4], [23, 1], [24, 5],
           [25, 8], [26, 6], [27, 10], [28, 6], [29, 3], [30, 9], [31, 5], [32, 1],
           [33, 7], [34, 8], [35, 7], [36, 4], [37, 6], [38, 10], [39, 7], [40, 6],
           [41, 5], [42, 3], [43, 7], [44, 6], [45, 7], [46, 9], [47, 12], [48, 5]]
      - label: "Positions turned about the source centre"
        style: points
        points:
          [[1, 12], [2, 12], [3, 12], [4, 15], [5, 12], [6, 9], [7, 10], [8, 10],
           [9, 12], [10, 10], [11, 9], [12, 8], [13, 8], [14, 9], [15, 5], [16, 9],
           [17, 10], [18, 12], [19, 12], [20, 12], [21, 18], [22, 16]]
      - label: "Real positions"
        style: points
        points:
          [[1, 33], [2, 33], [3, 33], [4, 33], [5, 33], [6, 33], [7, 33], [8, 33],
           [9, 33], [10, 33], [11, 33], [12, 33], [13, 33], [14, 33], [15, 33], [16, 33],
           [17, 33], [18, 33], [19, 33], [20, 33], [21, 33], [22, 33], [23, 33], [24, 33],
           [25, 33], [26, 33], [27, 33], [28, 33], [29, 33], [30, 33], [31, 33], [32, 33],
           [33, 33], [34, 33], [35, 33], [36, 33], [37, 33], [38, 33], [39, 33], [40, 33],
           [41, 33], [42, 33], [43, 33], [44, 33], [45, 33], [46, 33], [47, 33], [48, 33]]
---

## Plain-language summary
A radio source is usually powered by a black hole in some galaxy. To learn how far away it is, one must first find that galaxy. The LOFAR survey at 6 arcsec resolution blurs many sources into shapes whose centre falls on no galaxy, and its DR2 host list leaves them blank. The new LoTSS-HR images are about twenty times sharper. Where a sharp radio knot sits right on a faint galaxy, that galaxy is a candidate for the home of the source. Some of the matched parts are weak or diffuse. The list is meant for follow-up, for example with spectroscopy.

## What was counted
- Sources: LoTSS-HR DR1 sources with more than one Gaussian component, not flagged, with no optical position in the DR2 host list.
- Central part: a Gaussian within 3 arcsec of the DR2 position, or within 0.3 times the source size if that is larger.
- Match: a Legacy DR10 object within 0.6 arcsec of a central part. Gaia stars and point-like objects brighter than z = 20.5 are removed. Fainter point-like objects are kept and may not all be galaxies (16 of the 55).
- The cuts and the pass line (excess over shifted positions of at least 4 sigma) were written before the test sources were matched. That rule used shifts of 8 to 22 arcsec, which give 6.5 by chance and an excess of 9.2 sigma. The shifts of 10 to 26 arcsec quoted here come from a recount.

## Results
| Sample | Sources | Matched | Chance, rotated | Chance, shifted |
|---|---|---|---|---|
| Test | 410 | 33 | 11.0 | 6.5 |
| Earlier draws | 277 | 22 | 8.1 | 4.6 |
| Both | 687 | 55 | 19.1 | 11.1 |

Shifting a position by 10 to 26 arcsec leaves the neighbourhood of the radio source. Galaxies are more common near radio sources, so the shifted count may be too low. Turning each source's parts about its DR2 position keeps the distance from the centre. It can find the same galaxy again, so it is probably too high. With the matched galaxy left out it gives 6.4. We quote that higher figure first. The rotated test was added after the first count, as a harder check.

The matched galaxies are faint: the median z magnitude is 21.9, and 15 of the 33 test matches are fainter than 22. The median offset from the radio part is 0.26 arcsec.

## Already linked
For 13 of the 55 matches, SIMBAD or a published radio-galaxy table already ties the radio source to the same galaxy (9 of the 33 in the test sample). These are marked in the data file with the name or paper. They show that the method can find real hosts. The DR2 list simply did not carry them. The other matches have no such link to the same galaxy that we found. For four of them (ILTJ125727.76+342850.3, ILTJ132131.03+382254.4, ILTJ132711.77+283756.1 and ILTJ133839.60+302003.2) SIMBAD links the radio source to a different galaxy 2 to 3 arcsec from ours, so treat those four as doubtful. For ILTJ132131.03+382254.4 and ILTJ140253.28+330200.0 the DRAGNs catalogue lists a WISE host within 2 arcsec of our galaxy.

## Limits
- Each row is a candidate. Some are chance alignments, and no single row should be used as an identification without a further check.
- A sharp radio knot can be a hotspot in a lobe that happens to lie on a background galaxy. For the 25 test matches with no link in our first search we looked at the images. The radio structure supports the galaxy in 10, cannot decide in 10 and makes it doubtful in 4. In 1 the galaxy is probably wrong (ILTJ124629.24+284826.3, where a published host lies 20 arcsec away). The other 30 matches were not looked at.
- A part near the source centre stays near it when turned, so the rotated count cannot test such sources and is on the high side for them.
- The test sample is 410 of the 687 sources. The other 277 were set aside because some had been looked at while the cuts were set.
- No calculation of how large an excess we could detect was made before the data were opened.
- 25 of the 410 have no central part and cannot match.
- Only Legacy DR10 was searched. Hosts too faint for it are missed.
- Radio-galaxy tables that are very large, such as the VLASS component list, were not searched.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic; Grok, xAI) under the author's direction; the author takes responsibility for all claims.*
