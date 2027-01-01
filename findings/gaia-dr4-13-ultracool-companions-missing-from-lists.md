---
id: gaia-dr4-13-ultracool-companions-missing-from-lists
name: "13 faint companions of nearby stars, 11 of them very cool dwarfs; ten are in no earlier list we checked"
batch_count: 13
short_description: "Gaia DR4 finds 11 dwarfs near M8 to L2 and two less certain objects moving with a brighter star"
claim: "We list 13 faint companions that share the parallax and motion of a brighter star 24 to 122 pc away. Eleven are ultracool dwarfs, near M8 to L2 by brightness; two may be white dwarfs instead. They lie 0.6 to 29 arcsec from it, or 15 to 1,800 au in projection. Three were already listed as pairs by Hartman & Lépine 2020, without a type; we found the other ten in no earlier list. Ten had no parallax in Gaia DR3. A search of 7,486 dwarfs found 229 such pairs, against about one in shifted fields. Nine of the 13 also appear in images from the ground. Types are estimates; there are no spectra."
claim_type: new discovery
status: candidate
kind: ultracool-dwarf-companion-candidates
uat:
- L dwarfs
- Late-type dwarf stars
- Wide binary stars
- Brown dwarfs
- Trigonometric parallax
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/gaia-dr4-13-ultracool-companions-missing-from-lists/gallery.webp
  fov_arcsec: 14
  survey: auto
coords:
  ra_deg: 48.483581
  dec_deg: 67.081814
  epoch_mjd: 57936.375
identifiers:
- Gaia DR4 492483631882723712
- Gaia DR4 581485730896673408
- Gaia DR4 5443893385806317440
- Gaia DR4 5640849316010322432
- Gaia DR4 3749191920364231168
- Gaia DR4 5249745436530013824
- Gaia DR4 3071028889407882368
- Gaia DR4 3623437275096400640
- Gaia DR4 5383323794198148224
- Gaia DR4 3115658238179076736
- Gaia DR4 3725933027484694656
- Gaia DR4 210417667671898368
- Gaia DR4 571831365971285504
summary_rows:
- label: Companions
  value: 13, of which 11 are near types M8 to L2
  dim: from absolute G magnitude, compared with 1,353 dwarfs of known type
- label: Coolest
  value: "near L2, 2.8 arcsec from Gaia DR3 492483631886051328, 47 pc"
  dim: seen by Gaia only
- label: Nearest
  value: "2MASS J09511157-6318045, 24 pc: two dwarfs 0.65 arcsec (15 au) apart"
- label: Chance pairs
  value: about 1 among 229
  dim: average of four shifted fields; none closer than 5,000 au
- label: Seen from the ground
  value: 9 of 13
  dim: VISTA, Legacy Surveys, DECam or Pan-STARRS
reproduce:
  files:
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/companions.csv
    label: The 13 pairs with all measured values
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/left_out.csv
    label: Good pairs left out because others listed them first
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/PROTOCOL.md
    label: The rules, written before looking
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/q.py
    label: Gets the coolest dwarfs from Gaia DR4
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/qw.py
    label: Gets the slightly warmer dwarfs
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/mw.py
    label: Matches dwarfs to stars, with shifted fields
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/filt.py
    label: Removes known pairs, part 1
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/filt2.py
    label: Removes known pairs, part 2
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/wds.py
    label: Checks double star lists at year 2000 positions
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/indep.py
    label: Looks for the companions in ground surveys
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/final.py
    label: Builds the table and estimates types
  - path: findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/gallery.py
    label: Draws the picture
  repo: null
  data_inputs: "Gaia DR4 (Gaia@AIP); UltracoolSheet (type calibration); El-Badry et al. 2021 (Zenodo 4435257); VISTA VHS and Pan-STARRS images (CDS hips2fits); Legacy Surveys DR10 and NSC DR2 (NOIRLab)"
credit:
  observed_by: "ESA Gaia / DPAC; VISTA VHS; Pan-STARRS1; DESI Legacy Imaging Surveys; DECam"
  measured_by: "Gaia DPAC (positions, distances, motions); survey catalogues (colours)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and the image surveys"
known_check:
  date: '2027-01-01'
  sources:
  - "El-Badry et al. 2021, whole table, by position"
  - "Ultracool Dwarf Companion Catalogue (Baig et al. 2024); UltracoolSheet"
  - "Washington Double Star Catalog and Multiple Star Catalog, at year 2000 positions"
  - "Kervella et al. 2022; Gaia Catalogue of Nearby Stars; Kiwy et al. 2022; Rothermich et al. 2024"
  - "SIMBAD: objects around each pair, and titles of papers on them"
  - "E. Roske's public list, Zenodo 24956918, GitHub code search by Gaia number, all Skydex files by Gaia number"
  - "Gaia DR4's own tables of groups and resolved pairs"
  - "Hartman & Lépine 2020 and Tian et al. 2020, by position (added 2027-01-01, after posting)"
  - "Not checked: ADS full text"
  result: "None of the 13 was described as an ultracool companion. Three are listed as pairs in Hartman & Lépine 2020, without a type. Eleven are in at least one of two automatic Gaia DR4 tables (groups of stars, resolved pairs), without a type."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-13-ultracool-companions-missing-from-lists/companions.csv", "x": "host_parallax", "y": ["companion_parallax"], "err": "companion_parallax_error"}
    mode: "scatter"
    x_label: "Parallax of the star (mas)"
    y_label: "Parallax of the companion (mas)"
    series:
      - label: "Parallax of the companion (mas)"
        style: points
        points:
          [[21.22, 20.39, 0.95], [14.69, 17.68, 1.42], [17.15, 18.17, 0.37], [10.75, 13.37, 1.18], [12.06, 12.98, 0.82], [41.67, 41.03, 0.12], [13.09, 12.29, 0.44], [9.7, 10.1, 1],
           [8.2, 9.53, 0.93], [15.03, 15.06, 0.32], [9.41, 10.34, 0.88], [14.11, 15.95, 0.88], [10.73, 12.05, 0.55]]
---

## Plain-language summary
The smallest and coolest dwarfs are hard to notice next to brighter stars. The newest Gaia data give many of them a distance for the first time. We found 13 that sit at the same distance as a brighter star and move with it. Some are near the limit between the smallest stars and brown dwarfs.

## Introduction
A cool dwarf beside a star is useful because the star tells us its distance, and sometimes its age and composition. Older lists of pairs use Gaia DR3 or earlier data. Dwarfs without a good distance there could not be in them.

## Methods
We took dwarfs in Gaia DR4 with absolute G magnitudes fainter than 15.3, red colours and parallaxes of at least ten sigma. We looked for a brighter star with the same parallax and a speed difference that allows an orbit, within 20,000 au. We repeated the search with the stars shifted by one and two degrees. The first search stopped at magnitude 16.5; we extended it to warmer dwarfs after it worked, with the same rules for a match.

We then removed every pair found in the lists named under the known-object check, except Hartman & Lépine 2020, which we checked only after posting (see Corrections). Types come from the absolute G magnitude and are good to about one subtype.

## Results
![Each system in the reddest image available, before and after removing the light of the star. The circle is the place where Gaia puts the companion.](findings/assets/gaia-dr4-13-ultracool-companions-missing-from-lists/gallery.webp)

| Star | Distance (pc) | Separation (arcsec) | Separation (au) | Type | Seen in |
| --- | --- | --- | --- | --- | --- |
| Gaia DR3 492483631886051328 | 47.1 | 2.77 | 131 | L2 | Gaia only |
| Gaia DR3 581485730895958784 | 68.1 | 1.6 | 109 | L0 | Legacy Surveys |
| Gaia DR3 5443893282729363712 | 58.3 | 28.86 | 1,683 | L0 | VISTA, Legacy Surveys |
| Gaia DR3 5640848938056507264 | 93.0 | 19.39 | 1,803 | L0 | VISTA, DECam |
| Gaia DR3 3749191924658742016 | 82.9 | 6.24 | 517 | L0 | VISTA, Legacy Surveys |
| 2MASS J09511157-6318045 AB | 24.0 | 0.65 | 15 | M9 | Gaia only (pair not split) |
| HD 68972 | 76.4 | 11.21 | 856 | M9 | VISTA, Legacy Surveys |
| LP 737-76 | 103.1 | 5.61 | 579 | M9 | VISTA, Legacy Surveys |
| Gaia DR3 5383323798495507328 | 121.9 | 7.82 | 954 | M8 | VISTA, DECam |
| LSPM J0700+0205 | 66.5 | 3.39 | 225 | M8 | Pan-STARRS |
| Gaia DR3 3725933027483421440 | 106.3 | 3.51 | 373 | M8 | Legacy Surveys |
| TYC 3365-403-1 | 70.9 | 2.22 | 157 | M8, or a white dwarf | Gaia only |
| LP 4-132 | 93.2 | 2.14 | 200 | M8, or a white dwarf | Gaia only |

Nine companions show in ground images, and those with colours are as red as ultracool dwarfs should be. Three others, beside TYC 3365-403-1, LP 4-132 and Gaia DR3 492483631886051328, are lost in the glare of the star there. The pair 2MASS J09511157-6318045 is too close to split. These four rest on Gaia alone.

## Discussion
The dwarf 6.2 arcsec from Gaia DR3 3749191924658742016 differs from it by 1.7 km/s, more than the 1.1 km/s that we estimate for an orbit. That star has a poor Gaia fit, so it may itself be double, which would disturb its motion. For the dwarf near Gaia DR3 5443893282729363712 the parallaxes differ by 2.8 sigma.

Near M8 to L2 an old object is usually a very small star, and only a young one would be a brown dwarf. We do not know which these are. Spectra and sharper images are the next step.

Ten more good pairs are in a separate file because others listed them first. One of them may interest readers: the known third member of HD 2475, a bright double star at 32 pc, has the brightness of an L1 to L2 dwarf (absolute J of 11.9).

## Corrections
- 2027-01-01: Three of the 13 pairs are not new. Hartman & Lépine 2020 (ApJS 247, 66), which we had not checked, already list the companions of Gaia DR3 5443893282729363712, HD 68972 and Gaia DR3 5383323798495507328 as wide pairs from Gaia DR2. The third is in a separate table of that paper. They give no type for the faint stars, so the estimates here still add something. The title and claim now say that ten are in no earlier list we checked. We also checked Tian et al. 2020 and found none of the 13 there.
- 2027-01-01: The companions of LP 4-132 and TYC 3365-403-1 may be white dwarfs, and the page now says so. Both lie about 2.2 arcsec from a star about 8 magnitudes brighter, where Gaia's BP and RP colours are spoiled, and no other survey shows them. A second Gaia colour, the pseudocolour, is 1.47 ± 0.07 and 1.35 ± 0.07 for them, against 1.16 with a scatter of 0.04 for 1,137 cool dwarfs in the same range of brightness; white dwarfs of this brightness lie near 1.5. The test is not decisive close to a star: the companions of Gaia DR3 581485730895958784 and 3725933027483421440 also have high values (1.43 and 1.36 ± 0.08), yet Legacy Surveys images show them to be very red (i minus z of 1.5). The positions, parallaxes and motions are unchanged.
