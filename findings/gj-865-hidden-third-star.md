---
id: gj-865-hidden-third-star
name: "The nearby red dwarf pair GJ 865 probably hides a third star, and so do two other close pairs"
short_description: "In three close pairs one star is too heavy for its light, so a third star probably hides there"
claim: "In the red dwarf pair GJ 865, 13.7 pc away, the two stars have nearly the same brightness, but Gaia DR4 visits show that the fainter one holds only 0.390 ± 0.005 of the mass, where 0.485 is expected. The brighter star is thus about 1.6 times as heavy as its partner, which points to an unseen body beside it. TYC 3222-1936-1 (87 pc) shows the same, with 0.352 ± 0.011 against 0.463. HD 221871 (43 pc) does too, with 0.18 ± 0.02 against 0.34, but its steady velocity is hard to explain. No third star has been seen directly."
claim_type: new candidate
status: candidate
kind: close pairs with a hidden third body
uat:
- Trinary stars
- Low mass stars
- Stellar masses
- Solar neighborhood
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 339.6335
  dec_deg: -65.3792
identifiers:
- GJ 865
- HIP 111766
- Gaia DR4 6392272158181278080
- Gaia DR4 6392272119526875520
- HD 221871
- Gaia DR4 6525562963521761152
- Gaia DR4 6525562963521761024
- TYC 3222-1936-1
- Gaia DR4 1932947287084385792
- Gaia DR4 1932947287088297984
summary_rows:
- label: GJ 865, mass share of the fainter star
  value: 0.390 ± 0.005
  dim: 0.485 expected from the brightness
- label: GJ 865 A, lowest possible mass
  value: 0.39 solar masses
  dim: about 0.35 expected; about 0.5 if its partner is normal
- label: TYC 3222-1936-1, brighter star
  value: at least 0.80 to 0.88 solar masses
  dim: about 0.77 expected; about 1.2 if its partner is normal
- label: HD 221871 A, lowest possible mass
  value: 1.38 ± 0.06 solar masses
  dim: about 0.79 expected
- label: Comparison
  value: 247 pairs within 154 pc
  dim: typical difference from the expected share is 0.01; 9 pairs fail the test
reproduce:
  files:
  - path: findings/code/gj-865-hidden-third-star/pairs.csv
    label: All 247 pairs with expected and measured share
  - path: findings/code/gj-865-hidden-third-star/chart.csv
    label: The numbers in the chart
  - path: findings/code/gj-865-hidden-third-star/PROTOCOL.md
    label: Rules, with later changes
  - path: findings/code/gj-865-hidden-third-star/get_pairs.py
    label: Downloads the pair table
  - path: findings/code/gj-865-hidden-third-star/first_cut.py
    label: First cut and expected masses
  - path: findings/code/gj-865-hidden-third-star/get_visits.py
    label: Downloads the Gaia visits
  - path: findings/code/gj-865-hidden-third-star/aip.py
    label: Reads the archive
  - path: findings/code/gj-865-hidden-third-star/orbit.py
    label: Reads the visits and orbit formulas
  - path: findings/code/gj-865-hidden-third-star/curve_fit.py
    label: Fits a curved path
  - path: findings/code/gj-865-hidden-third-star/measure_share.py
    label: Measures the share and applies the rule
  - path: findings/code/gj-865-hidden-third-star/scan_gap.py
    label: Gap between the stars along the scan
  - path: findings/code/gj-865-hidden-third-star/stress_test.py
    label: Blending terms and random visits
  - path: findings/code/gj-865-hidden-third-star/wobble_search.py
    label: Search for short wobbles
  - path: findings/code/gj-865-hidden-third-star/wobble_fit.py
    label: Fit of the HD 221871 wobble
  repo: null
  data_inputs: "Gaia DR4 nss_resolved_pair and epoch astrometry (Gaia@AIP)"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (visits and pair table, which already holds these pulls); shares measured again by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic). Mitra and Cao (Skydex gaia-dr4-resolved-pair-orbit-480-census) and Haden Wasserbaech (Skydex gaia-dr4-eight-overweight-stars) used the same idea before on other pairs"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "SIMBAD with the titles of linked papers; WDS; GitHub code search by Gaia number; web searches by name"
  - "Skydex by Gaia number and name, including the two earlier pages on overweight stars"
  - "Kirkpatrick et al. 2024 (arXiv:2312.03639, table 4); Bergfors et al. 2010 (arXiv:1006.2377)"
  - "Added after publication: exopo.st (Thompson et al. 2026, arXiv:2611.12841, Gaia DR4 set of 22 December 2026) and OpenOrbit v2.4 (arXiv:2612.30798)"
  - "Not checked: ADS full text, lists of spectroscopic binaries in VizieR, the ESO archive (did not answer)"
  result: "All three pairs are known as pairs. GJ 865 was called a triple in older lists, but the 2024 census traces that third star to a likely catalogue misprint. We found no published sign of extra mass in GJ 865. The automatic fits of exopo.st do have signs for the other two (see the correction)."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gj-865-hidden-third-star/chart.csv", "x": "expected_share", "y": ["measured_share"], "by": "group"}
    mode: "scatter"
    x_label: "Mass share of the fainter star expected from brightness"
    y_label: "Mass share measured from the motion"
    series:
      - label: "Other pairs"
        style: points
        points:
          [[0.454, 0.4324], [0.3694, 0.3525], [0.4383, 0.4691], [0.4991, 0.5075], [0.4243, 0.4087], [0.4931, 0.5197], [0.4736, 0.5037], [0.4929, 0.504],
           [0.4326, 0.3998], [0.3887, 0.3857], [0.4978, 0.521], [0.4576, 0.4883], [0.4981, 0.5021], [0.4821, 0.4732], [0.49, 0.4917], [0.4962, 0.5026],
           [0.4921, 0.4884], [0.4764, 0.4853], [0.4964, 0.5132], [0.4958, 0.4929], [0.4567, 0.4759], [0.4329, 0.4186], [0.492, 0.4772], [0.4926, 0.5002],
           [0.493, 0.5083], [0.4826, 0.4874], [0.4977, 0.4671], [0.488, 0.4946], [0.4864, 0.5077], [0.4603, 0.5421], [0.496, 0.5015], [0.4503, 0.5468],
           [0.3905, 0.4107], [0.4995, 0.4477], [0.4294, 0.4092], [0.496, 0.4923], [0.4686, 0.4736], [0.4738, 0.4876], [0.4849, 0.4695], [0.4873, 0.4758],
           [0.4295, 0.4083], [0.4827, 0.4712], [0.4541, 0.5449], [0.4951, 0.5301], [0.4562, 0.5386], [0.4802, 0.4785], [0.339, 0.3414], [0.4535, 0.4678],
           [0.4019, 0.4874], [0.4242, 0.4359], [0.4663, 0.4636], [0.4481, 0.4419], [0.3817, 0.3848], [0.4988, 0.5376], [0.4791, 0.509], [0.4425, 0.5436],
           [0.4817, 0.4944], [0.4324, 0.3992], [0.4917, 0.4998], [0.486, 0.4794], [0.3863, 0.3526], [0.4567, 0.552], [0.4925, 0.4326], [0.4984, 0.4845],
           [0.4496, 0.4668], [0.4915, 0.4993], [0.3977, 0.3937], [0.4499, 0.5071], [0.3963, 0.4088], [0.4526, 0.4222], [0.4887, 0.4725], [0.3624, 0.3502],
           [0.4917, 0.5009], [0.4976, 0.4935], [0.4524, 0.4075], [0.4623, 0.4227], [0.4695, 0.4633], [0.4812, 0.4477], [0.4869, 0.4777], [0.4923, 0.5292],
           [0.422, 0.4126], [0.4005, 0.3838], [0.4888, 0.4866], [0.4002, 0.2912], [0.4919, 0.4829], [0.465, 0.4648], [0.4831, 0.4795], [0.4709, 0.4832],
           [0.4998, 0.5108], [0.4428, 0.4432], [0.4528, 0.4251], [0.3185, 0.3249], [0.4608, 0.4569], [0.4552, 0.4963], [0.416, 0.4032], [0.4052, 0.3818],
           [0.4743, 0.4779], [0.496, 0.4997], [0.4848, 0.5193], [0.4755, 0.4844], [0.4659, 0.579], [0.4747, 0.47], [0.4988, 0.4994], [0.4613, 0.4549],
           [0.3782, 0.3278], [0.4695, 0.4759], [0.4975, 0.4694], [0.4047, 0.4078], [0.4769, 0.4802], [0.4883, 0.4729], [0.4801, 0.4802], [0.473, 0.4794],
           [0.489, 0.5045], [0.4131, 0.4373], [0.4575, 0.4461], [0.4905, 0.4904], [0.4751, 0.482], [0.4708, 0.4692], [0.4003, 0.4043], [0.4995, 0.5035],
           [0.4421, 0.4881], [0.4694, 0.522], [0.4779, 0.4655], [0.4969, 0.4172], [0.4494, 0.4536], [0.4677, 0.4668], [0.4906, 0.4904], [0.4603, 0.3953],
           [0.4554, 0.4715], [0.4928, 0.475], [0.4362, 0.4534], [0.4991, 0.5026], [0.4698, 0.4888], [0.3951, 0.3973], [0.4844, 0.4682], [0.4926, 0.5297],
           [0.468, 0.4498], [0.4631, 0.4527], [0.4678, 0.4959], [0.4895, 0.5029], [0.455, 0.4642], [0.498, 0.4965], [0.4692, 0.4678], [0.4138, 0.4397],
           [0.4991, 0.5162], [0.4816, 0.516], [0.483, 0.4428], [0.4917, 0.4984], [0.4693, 0.4705], [0.4909, 0.4921], [0.4439, 0.3869], [0.45, 0.5423],
           [0.4855, 0.4818], [0.4328, 0.4206], [0.4999, 0.4803], [0.4857, 0.4574], [0.4908, 0.483], [0.417, 0.2971], [0.4366, 0.4386], [0.4843, 0.4805],
           [0.4683, 0.5302], [0.491, 0.4808], [0.4452, 0.5555], [0.4643, 0.4569], [0.4501, 0.4404], [0.4521, 0.5017], [0.4678, 0.419], [0.4963, 0.4911],
           [0.4996, 0.5255], [0.4811, 0.4945], [0.3455, 0.3381], [0.4991, 0.5332], [0.4989, 0.4903], [0.2688, 0.2504], [0.4902, 0.4965], [0.4655, 0.4841],
           [0.4941, 0.4879], [0.4743, 0.4844], [0.4953, 0.5029], [0.4158, 0.3551], [0.4295, 0.3933], [0.4905, 0.4784], [0.4264, 0.4345], [0.4956, 0.4967],
           [0.4645, 0.4614], [0.4832, 0.4847], [0.4941, 0.4961], [0.4778, 0.474], [0.4578, 0.4694], [0.4995, 0.5137], [0.4917, 0.5221], [0.3911, 0.3927],
           [0.4694, 0.4899], [0.4567, 0.4623], [0.3402, 0.3423], [0.4761, 0.4648], [0.4923, 0.5031], [0.3787, 0.3535], [0.4907, 0.4987], [0.4616, 0.5047],
           [0.4736, 0.5103], [0.4595, 0.4774], [0.455, 0.4619], [0.4925, 0.4846], [0.4965, 0.5049], [0.3367, 0.311], [0.4808, 0.4794], [0.3911, 0.3594],
           [0.4813, 0.4789], [0.4863, 0.4821], [0.4608, 0.5493], [0.4262, 0.4129], [0.4866, 0.4966], [0.455, 0.5575], [0.4442, 0.4343], [0.4518, 0.4521],
           [0.4862, 0.5168], [0.485, 0.4534], [0.4542, 0.4434], [0.4953, 0.4384], [0.3174, 0.311], [0.4791, 0.47], [0.4423, 0.4436], [0.4797, 0.4805],
           [0.4067, 0.427], [0.4888, 0.4941], [0.4951, 0.4977], [0.3758, 0.375], [0.4979, 0.5023], [0.4536, 0.5329], [0.4785, 0.5261], [0.4637, 0.4841],
           [0.4922, 0.4898], [0.4596, 0.4787], [0.496, 0.49], [0.4714, 0.477], [0.4979, 0.3873], [0.4732, 0.5004]]
      - label: "Too heavy, known before"
        style: points
        points:
          [[0.4578, 0.5808], [0.4378, 0.5742], [0.4691, 0.3665], [0.353, 0.251], [0.4797, 0.3539], [0.4538, 0.5431]]
      - label: "New here"
        style: points
        points:
          [[0.3375, 0.1825], [0.4629, 0.3528], [0.4852, 0.3893]]
---

## Plain-language summary
When two stars circle each other, the heavier one moves less. Gaia sees both stars move, so it shows directly how the mass is split. In most pairs the split fits the brightness very well. In GJ 865, a red dwarf pair 45 light-years away, the two stars look almost equal, yet one is about 1.6 times as heavy. The simplest reason is a dim third star close beside it, too close for Gaia to separate.

## How we found it
We used pairs in Gaia's table whose curved paths are measured for both stars. For 247 pairs we measured the mass share again from the single visits and compared it with the share expected from the brightness. The usual difference is only 0.01 (chart). Nine pairs fail by more than 4 sigma.

## The nine pairs

| Star that is too heavy | Distance | Share of fainter star | Expected | Status |
| --- | --- | --- | --- | --- |
| GJ 865 A | 13.7 pc | 0.389 | 0.485 | new |
| HD 221871 A | 43 pc | 0.182 | 0.338 | 27-day body also in exopo.st, see below |
| TYC 3222-1936-1, brighter star | 87 pc | 0.353 | 0.463 | heavy partner also in exopo.st |
| GSC 03672-01578, brighter star | 80 pc | 0.354 | 0.480 | SIMBAD already lists a spectroscopic binary |
| HD 29125 A | 61 pc | 0.251 | 0.353 | known double (Jenkins et al. 2011) |
| RX J1216.2+5053 | 38 pc | 0.366 | 0.469 | published (Babusiaux et al. 2026) |
| GJ 3697, fainter star | 35 pc | 0.581 | 0.458 | published (Babusiaux et al. 2026) |
| TYC 3820-1477-1, fainter star | 63 pc | 0.574 | 0.438 | published (Mitra and Cao) |
| Gaia DR4 503707412221293312 | 17 pc | 0.543 | 0.454 | listed by Mitra and Cao |

The rule picks up HD 29125 A, where a spectrum has shown two stars, without being told.

## Checks
- **Blended light.** We added terms for light spilling over from the partner and redrew the visits at random. The shares of GJ 865 and TYC 3222-1936-1 change by 0.011 at most.
- **Distance.** The share does not depend on it.
- **Brightness.** The result holds with the brightness from single visits in place of the catalogue.
- **Wobble.** We looked for a short wobble from the third body itself. GJ 865 and TYC 3222-1936-1 show none above the level of the comparison stars.

## HD 221871: a conflict
This star shows a strong extra wobble with a best period near 27 days. Such an orbit, seen nearly from the side, should shift the star's velocity by tens of km/s. Gaia's mean velocity has an error of only 0.22 km/s over 41 visits, so shifts that large seem ruled out. We therefore do not claim this orbit, and the extra mass is less certain than in the other two.

## Correction, 2 January 2027
The first version of this page called all three cases new. We had not checked exopo.st, a website with automatic fits to Gaia data. Its set of 22 December 2026 gives one star of TYC 3222-1936-1 a partner of about 1.16 solar masses, close to the 1.2 we find. For HD 221871 it lists a body on an orbit of about 27 days, the same wobble we describe, and an outer companion. These fits rest on very few random draws, and the conflict with the steady velocity of HD 221871 remains. GJ 865 is not in exopo.st, and none of the three is in the OpenOrbit catalogue.

## Limitations
- Nobody has seen the third stars. The evidence is the mass alone.
- The expected masses come from a hand-made table for normal dwarfs, good to about 7% per star. Nearly equal stars, as in GJ 865, depend on it very little.
- The rule was fixed after a first look at Gaia's own table, so this is not a census.

## What would settle it
A few spectra of GJ 865 A and TYC 3222-1936-1, spread over weeks, would show changing velocities. Sharper images could show a third star in a wider orbit.
