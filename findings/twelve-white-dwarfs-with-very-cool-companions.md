---
id: twelve-white-dwarfs-with-very-cool-companions
name: "12 white dwarfs with a very cool dwarf beside them, one of them in a triple star"
batch_count: 12
short_description: "Gaia DR4 and infrared images show M8 to M9 dwarfs beside 12 dead stars, which can tell their ages"
claim: "We list 12 white dwarfs, 64 to 133 pc away, each with an ultracool dwarf near type M8 or M9 that shares its parallax and motion. They are 1.5 to 52 arcsec apart, or 150 to 6,000 au in projection. Five pairs are in no published list that we checked. Seven were already listed as pairs or as sharing motion (El-Badry et al. 2021; Kervella et al. 2022), but we found no note that the companion is ultracool. One system has a third member, a red dwarf 25 arcsec away. Types come from brightness; there are no spectra of the companions."
claim_type: new discovery
status: candidate
kind: white-dwarf-ultracool-dwarf-pairs
uat:
- White dwarf stars
- Late-type dwarf stars
- Wide binary stars
- Stellar ages
- Trigonometric parallax
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/twelve-white-dwarfs-with-very-cool-companions/gallery.webp
  fov_arcsec: 14
  survey: auto
coords:
  ra_deg: 87.601114
  dec_deg: -19.789723
  epoch_mjd: 57936.375
identifiers:
- WDJ055024.35-194721.97
- Gaia DR4 2966488079752161280
- Gaia DR4 2966488075456355968
- WDJ223726.07+060414.16
- Gaia DR4 2706480895774745344
- Gaia DR4 2706480891480605184
- WDJ070142.94+183700.86
- Gaia DR4 3364779771707512064
- Gaia DR4 3364779776003792768
- WDJ181042.53+203246.74
- Gaia DR4 4527943918622124544
- Gaia DR4 4527943914325102080
- WDJ150233.84-174124.10
- Gaia DR4 6305318449331112320
- Gaia DR4 6305319922504916608
- WDJ144458.29-400802.63
- Gaia DR4 6102183160704340608
- Gaia DR4 6102183259490446464
- WDJ054016.12-195005.11
- Gaia DR4 2967036285081981312
- Gaia DR4 2967036289378717056
- WDJ202632.56+454933.16
- Gaia DR4 2083055736954942208
- Gaia DR4 2083055741240985472
- WDJ233659.88-443840.34
- Gaia DR4 6531752007098105088
- Gaia DR4 6531752011393246976
- GD 544
- Gaia DR4 2237151299446305408
- Gaia DR4 2237127625583090688
- WDJ154947.48+354432.38
- Gaia DR4 1372804382555189632
- Gaia DR4 1372804386847149312
- WDJ143222.15-445836.16
- Gaia DR4 6099223374187787904
- Gaia DR4 6099223412841328768
- Gaia DR4 2966488011035017856
summary_rows:
- label: Pairs
  value: 12, companions near M8 to M9
  dim: from absolute G and, separately, absolute J
- label: Triple
  value: WDJ055024.35-194721.97, 104 pc
  dim: white dwarf, M8 dwarf at 1.5 arcsec, red dwarf at 25 arcsec
- label: Chance pairs
  value: under 1 among 36
  dim: average of four shifted fields; none closer than 2,000 au
- label: Oldest clock
  value: "about 7 to 8 billion years, WDJ233659.88-443840.34"
  dim: cooling time alone, so a minimum
- label: Seen from the ground
  value: 12 of 12
  dim: each companion is found in red or infrared survey images
reproduce:
  files:
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/companions.csv
    label: The 12 pairs with all measured values
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/left_out.csv
    label: The other 24 pairs and why each was left out
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/PROTOCOL.md
    label: The rules, written before looking
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/q.py
    label: Gets the white dwarfs from Gaia DR4
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/dwarfs_cool.py
    label: Gets the coolest dwarfs
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/dwarfs_warm.py
    label: Gets the slightly warmer dwarfs
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/u.py
    label: Gets dwarfs with less precise parallaxes
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/match.py
    label: Matches the two lists, with shifted fields
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/nov.py
    label: Checks the lists of known objects
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/ground.py
    label: Looks for both stars in ground surveys
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/age.py
    label: Fits white dwarf models
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/final.py
    label: Builds the table
  - path: findings/code/twelve-white-dwarfs-with-very-cool-companions/gallery.py
    label: Draws the picture
  repo: null
  data_inputs: "Gaia DR4 (Gaia@AIP); Montreal white dwarf models, through the WD_models package of S. Cheng; UltracoolSheet (type calibration); El-Badry et al. 2021; NSC DR2, DES DR2 and Legacy Surveys DR10 (NOIRLab); Pan-STARRS1, VISTA VHS, UKIDSS, 2MASS and CatWISE (VizieR, CDS hips2fits)"
credit:
  observed_by: "ESA Gaia / DPAC; Pan-STARRS1; VISTA VHS; UKIDSS; 2MASS; DESI Legacy Imaging Surveys; DES; DECam"
  measured_by: "Gaia DPAC (positions, distances, motions); survey catalogues (colours)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. The white dwarfs themselves were known or listed as candidates by Gentile Fusillo et al. 2021, six of the pairs by El-Badry et al. 2021, and the common motion of another by Kervella et al. 2022"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and the image surveys"
known_check:
  date: '2027-01-01'
  sources:
  - "Bravo et al. 2025 (ultracool companions of white dwarfs): text and tables of the arXiv version, and its objects in SIMBAD"
  - "Wide ultracool companions to white dwarfs in Euclid DR1 (arXiv 2612.17138): text and tables"
  - "El-Badry et al. 2021, whole table, by Gaia number"
  - "Hartman & Lépine 2020 and Tian et al. 2020, by position (added 2027-01-01, after posting): only GD 544, which was already marked as a known pair"
  - "Ultracool Dwarf Companion Catalogue (Baig et al. 2024); UltracoolSheet; E. Roske's public list"
  - "Kervella et al. 2022; Washington Double Star Catalog; Multiple Star Catalog, at year 2000 positions"
  - "Kiwy et al. 2022 and Rothermich et al. 2024, at year 2000 positions"
  - "SIMBAD: objects at each position, and titles of papers on them"
  - "GitHub code search and all Skydex files, by Gaia number"
  - "Gaia DR4's own tables of groups and resolved pairs"
  - "Not checked: ADS full text"
  result: "None of the 12 was described as a white dwarf with an ultracool companion. El-Badry et al. 2021 list six as pairs: five as a white dwarf with an ordinary star and one, WDJ143222.15-445836.16, as two white dwarfs. Kervella et al. 2022 list common motion for four, including the close pair of the triple, and Shariat et al. 2025 list the triple itself. Eight, including the triple, are in the automatic DR4 table of groups, without types."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/twelve-white-dwarfs-with-very-cool-companions/companions.csv", "x": "wd_parallax", "y": ["companion_parallax"], "err": "companion_parallax_error"}
    mode: "scatter"
    x_label: "Parallax of the white dwarf (mas)"
    y_label: "Parallax of the companion (mas)"
    series:
      - label: "Parallax of the companion (mas)"
        style: points
        points:
          [[9.69, 10.57, 0.48], [9.05, 8.17, 0.94], [7.52, 9.03, 1.33], [9.41, 9.59, 1.46], [10.05, 11.08, 1.87], [9.41, 9.96, 0.67], [9.53, 9.05, 0.54], [9.32, 10.19, 0.31],
           [10.1, 10.77, 0.5], [15.53, 15.47, 0.22], [8.74, 8.67, 0.65], [8.65, 8.47, 0.67]]
---

## Plain-language summary
A white dwarf is what remains when a star like the Sun dies. It cools at a known rate, so it works as a clock. The smallest and coolest dwarfs have no such clock, and their ages are hard to measure. We found 12 white dwarfs that each have a very cool dwarf travelling with them, so the white dwarf can date both.

## Introduction
Pairs of a white dwarf and an ultracool dwarf (type M7 or later) are useful for testing how small objects fade with age. Gaia DR4 gives many faint dwarfs a distance for the first time, so it can show pairs that older lists could not.

## Methods
We matched 40,608 white-dwarf-like sources with 16,564 faint red dwarfs in Gaia DR4. A pair needed parallaxes that agree within the errors and a speed difference that allows an orbit, within 20,000 au. We repeated the match with the sky shifted by one and two degrees. The first match used dwarfs with precise parallaxes and gave 23 pairs. We then admitted less precise ones, with the same rules for a match.

This gave 36 pairs. We removed those already published, then looked for each star in ground surveys, because Gaia's colours can be spoiled by a close neighbour. Types come from a comparison with 1,353 dwarfs of known type. White dwarf ages come from Montreal cooling models with hydrogen atmospheres, fitted to Gaia brightness and one or two colours.

## Results
![Each pair in blue or shorter-wavelength light (left) and in red or infrared light (right). Blue circle: white dwarf. Red circle: cool companion, where Gaia puts it at the date of the image.](findings/assets/twelve-white-dwarfs-with-very-cool-companions/gallery.webp)

| White dwarf | Distance (pc) | Separation (arcsec) | Separation (au) | Companion type | White dwarf mass (suns) | Cooling time (billion years) |
| --- | --- | --- | --- | --- | --- | --- |
| WDJ055024.35-194721.97 | 104 | 1.5 | 152 | M8 | 0.66 to 0.86 | 2.3 to 2.9 |
| WDJ223726.07+060414.16 | 110 | 1.6 | 175 | M9 | 0.65 to 0.92 | 2.6 to 3.7 |
| WDJ070142.94+183700.86 | 133 | 3.0 | 397 | M8 | 0.47 to 0.69 | 1.9 to 3.1 |
| WDJ181042.53+203246.74 | 106 | 10.5 | 1,114 | M9 | 0.51 to 0.66 | 0.7 to 0.8 |
| WDJ150233.84-174124.10 | 100 | 15.9 | 1,583 | M9 | 0.52 to 0.63 | 1.3 to 1.4 |
| WDJ144458.29-400802.63 | 106 | 19.3 | 2,048 | M8 | 0.49 to 0.79 | 4.9 to 7.2 |
| WDJ054016.12-195005.11 | 105 | 4.3 | 452 | M8 | 0.8 to 0.93 | 5.0 to 5.6 |
| WDJ202632.56+454933.16 | 107 | 5.5 | 594 | M8 | 0.51 to 0.64 | 2.1 to 2.5 |
| WDJ233659.88-443840.34 | 99 | 7.4 | 732 | M8 to M9 | 0.54 to 0.73 | 6.7 to 8.3 |
| GD 544 | 64 | 19.0 | 1,226 | M9 | 0.55 to 0.73 | 0.2 to 0.3 |
| WDJ154947.48+354432.38 | 114 | 43.9 | 5,018 | M8 to M9 | 0.46 to 0.71 | 1.8 to 2.5 |
| WDJ143222.15-445836.16 | 116 | 52.1 | 6,024 | M8 | 0.42 to 0.63 | 2.6 to 4.0 |

The five in rows 2 to 6 are in no published list that we checked. The first was listed as sharing motion (Kervella et al. 2022), and the last six as pairs (El-Badry et al. 2021). The cooling time leaves out the life of the star before it became a white dwarf, so each is a minimum age. The ranges cover measurement errors and the two colours, not errors in the models.

**The triple.** Gaia DR3 2966488011035017856, a red dwarf of absolute magnitude 10.4 (near M3 to M4), lies 24.8 arcsec (2,600 au) from WDJ055024.35-194721.97. Its parallax is 9.64 ± 0.02 mas against 9.69 ± 0.12 mas, and the two move alike to 0.5 mas per year. Gaia's table of groups also joins the three. Shariat et al. (2025) had already listed this triple from DR3, without a type for the faint star; we missed that at first (credit added 2027-01-02). We used the red dwarf's more precise distance.

**A useful clock.** WDJ054016.12-195005.11 is heavy, about 0.8 to 0.9 solar masses. Such a white dwarf comes from a star that lived only a few hundred million years, so its cooling time of 5.0 to 5.6 billion years is close to the full age of its M8 companion.

## Ruled out

| Other explanation | Why not |
| --- | --- |
| Chance neighbours | Four shifted fields gave 0.75 pairs on average, all wider than 2,000 au, against 36 real ones |
| False Gaia sources | All 12 companions are in ground images in red or infrared light |
| Companions that are not ultracool | All have absolute J of 10.7 to 11.4, as M8 and M9 dwarfs do; two others failed this kind of test and were left out |

## Limits
- There are no spectra of the companions. Types are good to about one subtype, and the white dwarf ages assume hydrogen atmospheres.
- For lighter white dwarfs (below about 0.6 solar masses) the star before it may have lived for billions of years, so the cooling time says little about the full age.
- The speed of the companion of WDJ181042.53+203246.74 is at the edge of what an orbit allows, and the parallaxes in WDJ202632.56+454933.16 differ by 2.6 sigma.
- The list is not complete: the known pair GD 165 fails our cuts because Gaia observed its companion too few times.
- Spectra are the next step.
