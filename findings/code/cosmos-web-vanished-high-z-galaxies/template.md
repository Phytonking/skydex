---
id: cosmos-web-vanished-high-z-galaxies
name: 'C25-62770: a distant-galaxy candidate that faded between two Webb visits'
short_description: 'Webb source C25-62770, catalogued at photometric redshift 12.2, had faded from view two years later: probable transient'
claim: 'The Webb source C25-62770 (number 62770 in the COSMOS2025 catalogue, which gives it a photometric redshift of {{z_best}} with a 68 per cent range of {{z_l68}} to {{z_u68}}) was seen in April 2023 at {{f277}} +/- {{e277}} nJy (F277W) and {{f444}} +/- {{e444}} nJy (F444W), and had faded in April 2025: {{f356}} +/- {{e356}} nJy in F356W, where a steady source would give {{pred}} +/- {{epred}}. The drop is at least a factor of {{factor}} (2 sigma). By the rule we had fixed beforehand, in a circle of 0.15 arcsec, it is {{sigma}} sigma, just above our limit of 5. That figure depends on the method: {{r_below}} of {{r_n}} other noise estimates fall below the limit (range {{r_lo}} to {{r_hi}}), a circle of 0.20 arcsec gives only {{c20lo}} to {{c20hi}} and one of 0.10 arcsec {{c10lo}} to {{c10hi}}. The source is positive in all {{exp_n}} single exposures of 2023 and above 2.5 sigma in {{exp_clear}}; the last one in F444W shows it at only {{exp_weak}} sigma. It is a probable transient rather than a distant galaxy. We do not know its type or its distance, and we measured only two dates. A steady galaxy at redshift {{z_lo}} to {{z_hi}} with extreme emission lines could imitate the drop; that is very unlikely but not excluded. C25-62770 is the one faded source among {{main_n}} testable distant-galaxy candidates of COSMOS-Web that we selected ourselves from the catalogue or took from papers. Of these, {{ly_n}} had been tested before by @waydelyle; COS-z13-2, already known to have vanished, is not counted. We found no earlier report of this fading, but a search of the same images by a team at the Space Telescope Science Institute is not public, so others may have it.'
claim_type: new discovery
status: candidate
kind: transient
moving: false
discoverer: '@lbillings-pixel with Claude (Anthropic)'
discovered_date: '2027-01-02'
viewer: figure
images:
  figure: findings/assets/cosmos-web-vanished-high-z-galaxies/lead.webp
  figure_caption: 'C25-62770 (circle) in April 2023 and April 2025. Each image is 6 arcsec wide, north up, east left, with its own brightness scale. The 2025 images are 7 to 14 times longer exposures'
coords:
  ra_deg: 150.047616
  dec_deg: 2.202945
identifiers:
- 'COSMOS2025 62770'
- 'JWST J100011.43+021210.6'
summary_rows:
- label: April 2023
  value: '{{f277}} +/- {{e277}} nJy (F277W), {{f444}} +/- {{e444}} nJy (F444W)'
  dim: 'AB magnitude {{ab277}} and {{ab444}}; point-like'
- label: April 2025
  value: '{{f356}} +/- {{e356}} nJy (F356W), steady source {{pred}} +/- {{epred}}'
  dim: 'drop of {{sigma}} sigma by our rule, {{r_lo}} to {{r_hi}} with other noise estimates, {{c20lo}} to {{c20hi}} in a wider circle (limit 5)'
- label: Real in 2023
  value: 'Above 2.5 sigma in {{exp_clear}} of {{exp_n}} single exposures, {{exp_weak}} sigma in the last; 4 places on the detector'
- label: Distance
  value: 'Unknown; photometric redshift {{z_best}}, range {{z_l68}} to {{z_u68}}'
- label: Whole search
  value: '{{main_k}} of {{main_n}} testable distant-galaxy candidates faded'
  dim: '{{main_rate}} per cent (95 per cent range {{main_lo}} to {{main_hi}}) for sources that vanish completely; COS-z13-2 left out'
credit:
  found_by: '@lbillings-pixel with Claude (Anthropic)'
  measured_by: '@lbillings-pixel with Claude (Anthropic)'
  observed_by: 'NASA/ESA/CSA James Webb Space Telescope: COSMOS-Web (program 1727) and COSMOS-3D (program 5893)'
data:
  survey: JWST NIRCam, COSMOS-Web (1727) and COSMOS-3D (5893); COSMOS2025 catalogue
  release: 'MAST public products as of 2027-01-02; COSMOS2025 (J/A+A/704/A339)'
known_check:
  date: '2027-01-02'
  sources: [Skydex and its open PRs, Transient Name Server, SIMBAD, VizieR tables, arXiv, Zenodo, GitHub, Webb spectra in MAST]
  result: 'No report of fading and no spectrum found. Not public, so not checked: the transient search of the same images by the Space Telescope Science Institute'
reproduce:
  command: python3 findings/code/cosmos-web-vanished-high-z-galaxies/verify.py findings/code/cosmos-web-vanished-high-z-galaxies findings/cosmos-web-vanished-high-z-galaxies.md
  files:
  - path: findings/code/cosmos-web-vanished-high-z-galaxies/verify.py
    label: Recompute the numbers on this page from the tables (Python 3, no packages)
  - path: findings/code/cosmos-web-vanished-high-z-galaxies/bands.csv
    label: C25-62770 in the seven Webb near-infrared images used here
  - path: findings/code/cosmos-web-vanished-high-z-galaxies/exposures.csv
    label: The single exposures of 2023
  - path: findings/code/cosmos-web-vanished-high-z-galaxies/blanks.csv
    label: Later flux of the empty places beside each tested source, from which the rates follow
  - path: findings/code/cosmos-web-vanished-high-z-galaxies/tested.csv
    label: All {{all_n}} tested sources, both years
  - path: findings/code/cosmos-web-vanished-high-z-galaxies/controls.csv
    label: The {{ctl_n}} steady comparison sources
  - path: findings/code/cosmos-web-vanished-high-z-galaxies/prereg.md
    label: Plan written before any later image was measured
  - path: findings/code/cosmos-web-vanished-high-z-galaxies/checks.md
    label: How the checks of a faded source are read, fixed before they were made
  - path: findings/code/cosmos-web-vanished-high-z-galaxies/amendments.md
    label: Every later change with its reason (A1 to A7)
---

Webb's COSMOS-Web survey (2023 to 2024) found many faint red dots that may be galaxies of the first few hundred million years. A distant galaxy can't fade away in two years; a supernova can. COSMOS-3D has since imaged much of the same sky again, so we checked which candidates were still there.

This follows two earlier works. @waydelyle showed that the published candidate COS-z13-2 had vanished ([Skydex](https://skydex.org/cos-z13-2-vanished-jwst-transient)), and then checked 254 named candidates in several fields and found no new case; one other, AT 2022aews, was already known ([Zenodo 25792649](https://doi.org/10.5281/zenodo.25792649)). We went through the much longer COSMOS2025 catalogue, and used COS-z13-2 as the test case that our method had to find.

## The source

| Date | Filter | Brightness (nJy) |
|---|---|---|
| 15 April 2023 | F115W | {{F115W2023}} +/- {{eF115W2023}} |
| 15 April 2023 | F150W | {{F150W2023}} +/- {{eF150W2023}} |
| 15 April 2023 | F277W | {{F277W2023}} +/- {{eF277W2023}} |
| 15 April 2023 | F444W | {{F444W2023}} +/- {{eF444W2023}} |
| 18 April 2025 | F115W | {{F115W2025}} +/- {{eF115W2025}} |
| 18 April 2025 | F200W | {{F200W2025}} +/- {{eF200W2025}} |
| 18 April 2025 | F356W | {{F356W2025}} +/- {{eF356W2025}} |

These values use the noise of a wider area than the rule did, so some errors differ from those at the top. With this table the drop is {{w_sigma}} sigma instead of {{sigma}}; the {{r_n}} other estimates in the claim use four areas, one of them twice, and three methods. In wider circles the measured light hardly changes, but the noise grows, so the drop is less certain. Against F444W alone it is {{s444only}} sigma. The share of light that was left does not need a noise estimate, though noise still affects it: C25-62770 kept {{ratio}} of its expected brightness, while the lowest of {{ctl_others}} steady sources kept {{ctl_next}}.

- **It was real.** It is positive in all {{exp_n}} exposures. All {{sn277}} in F277W and the first three in F444W show it above 2.5 sigma; the last F444W exposure gives only {{exp_weak}} sigma. Together they give {{s277}} +/- {{se277}} and {{s444}} +/- {{se444}} nJy, and without the best exposure each filter still has at least {{jk444}} sigma. The telescope moved between exposures, so the source fell on 4 places of the detector, {{dmin}} to {{dmax}} pixels apart. Bad pixels and light left over from an earlier bright star would not follow it. The diffraction spike of a bright star passes {{sp23}} arcsec away in 2023 and {{sp25}} in 2025, clear of the source.
- **It was gone.** F356W shows nothing there, and {{nb_n}} neighbours have {{nb_med}} times their expected brightness (median). F200W, a longer exposure, is empty too: below {{f200lim}} nJy (2 sigma). For a source equally bright at 2.0 and 2.8 micron that alone is a drop of {{sig200}} sigma; this test was not part of our rule.
- **It did not move away.** Between the two filters of 2023, {{mo_min}} minutes apart, it moved by less than we can measure, which excludes anything in the Solar System nearer than about {{mo_au}} au. Nothing new lies within 2 arcsec in 2025, so a nearby dwarf star would have to move by more than 1 arcsec a year.
- **Blind test.** An AI reader judged 20 unlabelled image sets. It called C25-62770 there and then gone. It called none of {{bl_steady}} steady sources gone and saw nothing at {{bl_blank}} empty places.

## What it may be
A supernova is the usual explanation for such a source, and a similar case at a claimed redshift of 14 has been explained as a likely one (arXiv 2607.18972). Nothing here proves it: we measured two dates and have no spectrum and no visible host galaxy. The nearest source in the 2025 images is {{host_sep}} arcsec away, and we have not checked its distance. A ground-based catalogue (Capak+ 2007) lists a galaxy {{gal_sep}} arcsec away with photometric redshift 0.60; the Webb images show nothing at that place.

Redshift {{z_best}} is only the catalogue's best fit to colours that assume a galaxy. F150W, where such a distant object should be dark, gives a weak positive value, but {{high150}} per cent of the empty places around it do so too. The negative F115W value is likewise within chance ({{low115}} per cent). A flare inside a distant galaxy too faint to see is not excluded.

**A steady galaxy that imitates a fade.** At redshift {{z_lo}} to {{z_hi}} the strong lines of oxygen and hydrogen fall in F277W and F444W, and F356W sees none of them. Such a galaxy would need rest-frame line widths above about {{ew1}} angstrom in both bands (2 sigma), or {{ew2}} if F200W is used too (flat spectrum). That is extreme, but our rule does not guard against it. @waydelyle gave the same argument for COS-z13-2. The COSMOS-3D spectra cover the hydrogen line and could settle it; we have not searched them.

## The search
We fixed the rule, the list and the wording before measuring any later image. A source counts as faded if F356W is at least 5 sigma below the straight line between F277W and F444W, and also clearly below half of the fainter of the two.

| Group | Testable | Faded | Rate |
|---|---|---|---|
| Distant-galaxy candidates (our selection above redshift 8, or named in papers) | {{main_n}} | {{main_k}} | {{main_rate}} per cent ({{main_lo}} to {{main_hi}}) |
| Compact sources with similar colours | {{d_n}} | {{d_k}} | below {{d_hi}} per cent |
| Other sources with catalogue redshift above 8 | {{c_n}} | {{c_k}} | below {{c_hi}} per cent |

- The ranges hold at 95 per cent ("below" is a one-sided limit) for sources that **vanish completely**, and allow for the share of those we would have missed (the first group counts as {{main_eff}} sources). Partial fades are mostly missed: if a fifth of the light stayed, the first group would count as only {{main_eff20}} and the limits of the other two would be {{d_hi20}} and {{c_hi20}} per cent; with two fifths left we would find almost none.
- {{ly_n}} of the {{main_n}} had been tested by @waydelyle, who called {{ly_steady}} steady and {{ly_up}} brighter. We find none of them faded. We know of no earlier test of the other {{ly_new}} for fading. Of those, {{sp_new}} have published spectra, so they were known to be real galaxies (marked in `tested.csv`, {{sp_n}} in all groups).
- COS-z13-2 passed as the test case and is in no count. C25-62770 is one of only {{b_n}} testable candidates in the group with the highest redshifts (above 11), which the plan also counts alone: {{b_rate}} per cent, 95 per cent range {{b_lo}} to {{b_hi}}.
- Of {{ctl_n}} steady sources the rule flagged {{ctl_fired}}, and its images show bad pixels, not a star-like source.
- **Near miss.** C25-598297 fell from {{nm_pred}} to {{nm_f356}} +/- {{nm_e356}} nJy ({{nm_sigma}} sigma) but missed the second part of the rule, and one of its two F444W exposures is weak ({{nm_jk}} sigma). The blind reader also called it gone. We do not claim it.
- **Two more low sources.** C25-681210 (first group) kept {{l1_ratio}} of its expected brightness ({{l1_sigma}} sigma) and C25-52860 (second group) {{l2_ratio}} ({{l2_sigma}} sigma). Both are lower than every steady source but fail the rule. We have not examined them further and do not claim them.
- About half of the second group and 40 per cent of the third are not in the archive's 2023 images at all, mostly entries of zero size. They are probably artefacts of the catalogue's own images and were not counted as testable. C25-62770 has zero size in the catalogue too, as {{zero_n}} of the {{all_n}} tested sources do, but the archive's images show it.

## Not checked
- Other public images whose footprints cover the place were not measured: Hubble (2003 to December 2026) and Webb mid-infrared (December 2022, May and December 2025).
- Franco+ 2026 (arXiv 2508.04791, version 2) chose 14 galaxies above redshift 11 from the same catalogue and print 10, apparently in order of catalogue number. C25-62770 would fall between the first two and is not there, so it is probably not in their sample. Our version of their cuts is looser.
- 109 of the 117 variable sources of arXiv 2508.14350 are not printed, and the transient search of these images by the Space Telescope Science Institute is not published.
- The large COSMOS-3D spectral catalogue (arXiv 2610.13920) and two compilations of Webb spectra were not searched. No slit of the Webb spectra in MAST lies within 20 arcsec.
- The Transient Name Server had no report within 30 arcsec on 2 January 2027. Teams don't report everything there.

In the public copy of the plan one name is replaced by "the operator".

Code and history: https://github.com/lbillings-pixel/skydex/tree/COMMIT/analysis/cosmos-web-vanished-high-z-galaxies
