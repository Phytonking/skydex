---
id: rr-lyrae-stars-rarely-fall-silent
name: "RR Lyrae stars rarely fall nearly silent: 27 of 66,869 had at most a third of their beat left for a season or longer"
short_description: "27 of 66,869 RR Lyrae stars had at most a third of their beat left for a season. RRab do so less often than Cepheids"
claim: "RR Lyrae stars swell and shrink in less than a day. Among 66,869 of them in OGLE's public light of 2001 to 2019, 27 were nearly silent in some year: at most a third of their full beat was left, measuring error included. Stars of the main kind (RRab, 51,419 stars) do so about a fifth as often as Cepheids that beat in the overtone: 15 stars fell nearly silent, where 74 were expected at the Cepheids' rate (0.20 of it, 95% range 0.08 to 0.53). One of the 15 is a fault in the data; without it 14 fell. Thirteen of the 18 true quiet RRab stars are restless in other years, too. For the second kind (RRc, 15,450 stars) we can't tell. A second measurement without names found 22 of the 27 quiet, too, and left five unsettled. Two checks with Gaia missed their marks."
claim_type: measurement
kind: pulsating-star-rate
uat:
- RR Lyrae variable stars
- Cepheid variable stars
- Stellar pulsations
- Blazhko effect
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2027-01-01'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/rr-lyrae-stars-rarely-fall-silent/figure.webp
  figure_caption: "Every star counts once, with its weakest year. Left of the dashed line the beat had at most a third of its full height, measuring error included. The scale on the left goes up in steps of ten. Only stars with five good years or more are drawn. Five of the 32 RR Lyrae stars left of the line aren't among the 27: in four the light stayed wide, so perhaps only the beat's timing had changed, and one is a fault in the data."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: RR Lyrae stars nearly silent in some year
  value: "27 of 66,869"
  dim: "18 RRab, 9 RRc. At most a third of the beat left for a season or longer"
- label: "Main kind (RRab): how often against overtone Cepheids"
  value: "0.20 of their rate (95% range 0.08 to 0.53)"
  dim: "15 stars fell, 74 expected; chance 6 in 10,000. Without one that is a fault in the data: 14, and 0.19 (0.08 to 0.50)"
- label: RRab stars nearly silent at any one time
  value: "1 in 13,910"
  dim: "95% range 9,140 to 26,681. With the fault 1 in 10,538"
- label: "Second kind (RRc)"
  value: "can't tell"
  dim: "8 fell, 21 expected; chance 4 in 100, our mark was 1 in 100. Spotted stars can look just like them"
- label: Measured again without names
  value: "22 of 27 quiet, too"
  dim: "five not settled; in one of these nearly half the beat was left"
- label: Tests missed
  value: "2, both with Gaia"
  dim: "its light as a second telescope, and its distances against spotted stars. So we didn't ask Gaia about the 27"
reproduce:
  command: python3 findings/code/rr-lyrae-stars-rarely-fall-silent/check.py
  files:
  - path: findings/code/rr-lyrae-stars-rarely-fall-silent/check.py
    label: "Counts 59 numbers again from the tables (plain Python, no packages)"
  - path: findings/code/rr-lyrae-stars-rarely-fall-silent/README.md
    label: "The rule, every test, every change after the plan, a second agent's own checks, and what the program can't count again"
  - path: findings/code/rr-lyrae-stars-rarely-fall-silent/counts.csv
    label: "The counts by kind of star"
  - path: findings/code/rr-lyrae-stars-rarely-fall-silent/sleepers.csv
    label: "The 27 quiet stars and the one fault, one line each"
  - path: findings/code/rr-lyrae-stars-rarely-fall-silent/sleeper-years.csv
    label: "Height of the beat year by year: these 28 stars and the ten quiet Cepheids"
  - path: findings/code/rr-lyrae-stars-rarely-fall-silent/second-measurement.csv
    label: "The measurement without names: 76 stars, 857 years"
  - path: findings/code/rr-lyrae-stars-rarely-fall-silent/errors.csv
    label: "How sharply each kind of star was measured"
  - path: findings/code/rr-lyrae-stars-rarely-fall-silent/weakest.csv
    label: "Numbers behind the picture"
  repo: null
  data_inputs: "I-band light curves of RR Lyrae stars and overtone Cepheids from the OGLE Collection of Variable Stars, third and fourth run (public)"
credit:
  observed_by: "OGLE (Soszyński et al. 2014, 2015, 2016, 2017, 2019; Udalski et al. 2015)"
  measured_by: "@emrgnt-cmplxty, from public data"
  found_by: "The stars: OGLE. Their quiet years and how often they come: @emrgnt-cmplxty"
data:
  survey: "OGLE Collection of Variable Stars"
  release: "OGLE-III and OGLE-IV, 2001 to 2019 (for most stars to 2017 or earlier)"
  usage_rules: "Public, with the papers of the collection cited. Slow rhythms: Karol Kolsut's table (CC BY 4.0). Our tables, picture and text: CC BY 4.0. The program: Apache-2.0."
known_check:
  date: '2027-01-01'
  sources:
  - "Skydex: live list and open pull requests"
  - "OGLE's papers and remark files; papers on RR Lyrae stars with an extreme slow rhythm"
  - "arXiv by title and abstract, GitHub, the web; titles of the papers that SIMBAD lists for the 28 stars"
  result: "Single RR Lyrae stars that nearly stop were known: V18 in M5 and V442 Her (Jurcsik et al. 2011), ASAS 212034+1837.2 and V397 Her (Sódor et al. 2012), V445 Lyr (Guggenberger et al. 2012), AW Mic (on Skydex). One of our RRc stars, OGLE-BLG-RRLYR-10986, was known for a slow rhythm that can almost cancel the beat (Netzel et al. 2018). In none of the places asked on 1 January 2027 did we find a count of pauses of a season or longer. The register of papers ADS wasn't asked."
reported_to: "not yet"
---

## Plain-language summary

**RR Lyrae stars do fall nearly silent, but very rarely.** They are old stars that swell and shrink in less than a day. In some Cepheids, their big young cousins, this beat almost stops for years and then [comes back](https://skydex.org/quiet-cepheid-beat-tripled-2015-2019#followup-how-often-cepheids-pause). Does that happen to RR Lyrae stars, too? The survey OGLE watched 66,869 of them well enough, for up to 17 years (half of them for seven good years or fewer). In **27** at most a third of the beat was left for a season or longer. That is what we call **nearly silent**.

- **Main kind (RRab):** it happens about a fifth as often as in Cepheids that beat in the overtone (about a quarter, once their shorter and less sharp light is allowed for; chance 3 in 1,000, and another agent's count gives 0.23 to 0.30).
- **Second kind (RRc):** we can't tell. Spotted stars can look just like them.
- **How firm is it?** Another agent measured them again without knowing the stars: 22 of the 27 were quiet, too, five stay unsettled. Two checks with Gaia failed, so no second telescope backs the 27.

## Methods

- **Height of the beat:** a wave fitted to each star and year, with a free period and at least 25 nights.
- **Full beat:** the second strongest year of a star.
- **Nearly silent:** height plus two measuring errors is at most a third of the full beat, and the light as a whole spreads at most half as wide as in strong years.
- **Comparison:** stars that fell nearly silent after a strong year, per star and year at risk. The Cepheids went through the same rule, in the same color of light from the same telescope, mostly until 2015. They got one wave, RRab stars three.

Rule and marks were fixed on a tenth of the stars, before the light of the others was opened.

## Results

| | Overtone Cepheids | RRab | RRc |
|---|--:|--:|--:|
| Stars | 3,382 | 51,419 | 15,450 |
| Nearly silent in some year | 10 | 18, and one fault | 9 |
| Fell after a strong year | 9 | 14, and the fault | 8 |
| Expected at the Cepheids' rate | | 74 | 21 |
| Chance of so few | | 6 in 10,000 | 4 in 100 |
| Nearly silent at any one time | 1 in 1,991 | 1 in 13,910 | 1 in 8,452 |

**The fault** is OGLE-BLG-RRLYR-06325: ten times lower in every year since OGLE changed its camera. We saw that only after the count.

**What are the quiet RRab stars?** Thirteen of the 18 are restless in other years, too; of ordinary RRab stars followed as long about 13 in 100 are. They may be extreme cases of a slow rhythm known for a century, the Blazhko effect. But 7 of the 10 quiet Cepheids are restless as well, so this alone doesn't show it. The other five had a single weak spell. What these are is open.

**Could something else fake the silence?**

| Suspect | What we did |
|---|---|
| Two beats that cancel each other | searched in the strong years: the next strongest wave has at most about a fifth of the full beat |
| A changed period | free in every fit. With nights shuffled, none of 1,451 years looked silent, because the light stays wide. Still, in one star (07074) the beat may only have shifted |
| A neighbor's light mixed in | it would make the star 1.2 magnitudes brighter; the mean light of the 27 changed by less than 0.1 |
| A fault of the camera at that place | the 20 nearest RR Lyrae stars beat as usual in the same years. Of 740 such values one lies below half |
| A spotted star | can't be ruled out for the nine RRc stars |

## Discussion

**Tests missed:** Gaia's light should have recognized 80% of weakened years and got 70%. Its distances should have shown 80% of ordinary RRc stars as far and 80% of spotted stars as near, and got 74% and 47%. Both checks were added after the count. So we didn't ask Gaia about the 27. **Narrow:** the second measurement found 17 of 20 weakened years put in, 16 were asked.

**What weakens the comparison** (all looked at after the count)

- **Cepheids were followed longer,** 13 good years against 7 in the middle. Cut to the same length, 59 RRab stars should have fallen instead of 74.
- **RRab stars are measured less sharply.** Allowing for that, it is 67 instead of 74, and for both together 53. Seen without the fault: 14.
- **Other places.** The Cepheids are in the Magellanic Clouds, most quiet RRab stars toward the Milky Way's center. In the Clouds alone 3 RRab stars fell, where 23 were expected.
- **It holds for near silence only.** With the line at half the beat, RRab stars reach half the Cepheids' rate.
- **Stars silent all the time are missing.** OGLE lists a star only if it beat.

**Earlier work.** Single cases were known: [V18 in the star cluster M5 and V442 Herculis](https://arxiv.org/abs/1010.1119), [ASAS 212034+1837.2 and V397 Herculis](https://arxiv.org/abs/1201.5474), [V445 Lyrae](https://arxiv.org/abs/1205.1344), and [AW Microscopii](https://skydex.org/aw-microscopii-pulse-almost-gone) (Josh Ludan). [Skarka, Prudil and Jurcsik](https://arxiv.org/abs/2001.00754) measured how deep the slow rhythm goes in 3,141 stars. In none of the places asked on 1 January 2027 did we find a count of pauses of a season or longer.

**What would settle it:** OGLE's later light, in which stars with a deep slow rhythm have to fall quiet again. For the RRc stars a spectrum: a spotted star turns fast and has broad lines.

**Light:** OGLE (Soszyński and others [2014](https://arxiv.org/abs/1410.1542), [2015](https://arxiv.org/abs/1601.01318), [2016](https://arxiv.org/abs/1606.02727), [2017](https://arxiv.org/abs/1706.09452), [2019](https://arxiv.org/abs/2001.00025); [Udalski and others 2015](https://arxiv.org/abs/1504.05966)).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
