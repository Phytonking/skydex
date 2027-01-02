# Files for the follow-up on the partner of the star of 1905 and 1948

`python3 check.py` counts the numbers of the text again (plain Python, no network, only the tables here).

| File | What it holds |
|---|---|
| `tess_half_hours.csv` | TESS's light at the star in half hours, five sectors (a sector is about 25 days on one part of the sky). Sum of 3 x 3 pixels. Changes that the pixels around it share, and slow changes over three days, are taken off |
| `dip_times.csv` | The middle of the dips in each sector |
| `folded.csv` | The numbers in the chart: the half hours laid on one clock, in steps of two hours |
| `dark_energy_camera.csv` | All 50 measurements of the star in the NOIRLab Source Catalog (second release), and two neighbors on the four nights of May 2018. `btjd` is worked out from `mjd`, good to 6 seconds. Flag 3: a neighbor is close and was separated |
| `gaia_visits.csv` | Gaia's 69 single visits, from its fourth release |

BTJD is the barycentric Julian date minus 2,457,000.

## The clock

- **Middle of a dip: BTJD 1659.9351 + 2.233541 x N**, from the sectors of 2019, 2021, 2023 and 2025. With 2026: 2.233538 days.
- **The error of 0.00003 days** isn't only the formal one. The dips come up to 0.02 days early or late, probably because the gas around the hot star changes. So 0.017 days were added to every middle. Another shape of the dip gives 2.233536 days, the second agent 2.23353 ± 0.00004. Four middles are few, so the error itself is rough. With one of them left out, 2.23353 to 2.23358.
- **Search in each sector alone**, strength of the beat and of the strongest beats at 20 neighboring places: 40 against 14 in 2019, 45 against 12 in 2021, 17.5 against 15.7 in 2023, 16.0 against 13.2 in 2025, 8.9 against 17.6 in 2026. The mark, set before, was "more than twice the neighbors in two sectors". Only the first two met it. The best try of 2026, 1.12 days, is about half of our beat, but at this strength that can be chance.
- **Not half or double.** Half way between two dips there is none. In an orbit of 4.47 days two stars would have to take turns, and even and odd dips would differ. In 2019 and 2021 they agree within about a tenth, whichever way we draw the light beside them. A dip takes 59 to 85% of the light (May 2018), and two stars can't both lose more than half. The two nights of May 2018 lie four dips apart, so alone they couldn't tell.
- **Other counts of the cycles.** The sectors lie two years apart, so 2.2404 and 2.2267 days fit the first four nearly as well. By those clocks the star would have been 0.9 to 1.0 days away from a dip on 10 and 19 May 2018, when it was faint, and the dip of 2026 would come 1.1 days off. Both were noticed after the look.

## The second measurement

An agent that didn't know the star got the pixels of eight places from 2019, 2021 and 2023, numbered by lot and with shifted times: this star, two known eclipsing stars and five ordinary places. It wrote its own rule and program.

- Both known beats came out right, one of them only as "unsure", because that light swings like a wave. None of the five ordinary places was called regular.
- **This star: regular, 2.23353 ± 0.00004 days,** lost light 0.06 to 0.14 pixels (1 to 3 arcseconds) from its place.
- The agent changed its rule once, after a rehearsal with invented dips and before it opened the eight places. By the first rule this star would have been "unsure". The new rule also said "yes" at 4 of 80 other positions, which look like real changing stars.

## May 2018

| | Mark | Result |
|---|---|---|
| Fainter inside the dip than outside, in each of four colors | 0.5 magnitudes | i 1.0, z 1.0, r 1.6, g 2.1: met |
| Neighbors within 5 arcseconds on the same nights | less than half as much | at most 0.08: met. Two of the four have no measurement then |

- **Order:** the plan with clock and marks was registered on 30 December 2026 at 20:08 UTC, and the brightnesses were loaded a minute later. Before that we had only asked for the dates.
- **Could it have failed?** A clock with the same period and any other start puts the four nights on the right sides in about 3.5 of 100 cases. The star's own restlessness: outside the dips, 15 of 36 pairs of Gaia's visits 1 to 12 days apart differ by half a magnitude or more. That alone would pass in about 4 of 100 cases. Few visits and pairs that aren't independent make this rough, so we say 4 to 10.
- **The same bright state?** For 19 May yes: the nights of 12 and 21 May, before and after, agree within 0.05 magnitudes. For 10 May there is only the night of 12 May, two days later.
- **Other nights:** on 30 April 2019, 0.2 days before the middle, the star was 0.2 to 0.3 magnitudes fainter than a night later. The other nights lie outside the dip and say nothing about it.
- To ask again: table `nsc_dr2.meas` at NOIRLab's Astro Data Lab, objects `161921_136903` (the star), `161921_136906` and `161921_136932`.

## Is it this star, and is it an eclipse?

- **Neighbors:** the light lost in 2019 is that of a star of magnitude 16.6. Within 9 arcseconds Gaia lists no other star brighter than 18.4. The nearest brighter ones (17.2 and 17.0) stand 9.5 and 11.4 arcseconds away, and the lost light lies within 3 arcseconds of our star. Gaia's tables name 67 other changing stars within an arcminute, none with this beat, its half or its double.
- **The dip keeps time from 2019 to 2026 and takes away 59 to 85% of the light.** A spot wouldn't, and a star pulled out of shape changes far less and twice in each orbit. The dip is deeper in green than in red, as expected if a cooler partner covers hot gas.
- **85% fits a partner in front of a gas disk.** We drew a flat disk that fills 60 to 85% of the room around the hot star, and the partner as a ball. Seen within about 10 degrees of edge-on, 82 to 100% of the disk's light is hidden in the middle of the dip.
- **In the faint state the dip nearly vanishes:** in August 2017 five visits within 17 hours, in and out of it, stay between G 19.36 and 19.53. So the hot gas gives little light then.
- **Gaia is no test of its own.** Four faint visits on three dates lie in the dips, but we had seen them before and used them to choose the count of the cycles.

## Size and distance

- **Size:** a partner of 0.5 to 1.4 times the Sun's mass that fills its room (Eggleton's formula) beside a white dwarf of 1.0 to 1.35: 2.6 to 3.9 times the Sun's size. Beside a black hole of six Suns it is nearly the same. The length of the dip, 0.24 days at half its depth, also asks for a partner of about three times the Sun's size or more. That estimate was made after the look and is simple.
- **We assume that the partner fills its room.** The restless blue light speaks for flowing gas, but only a spectrum would show it.
- **Distance:** the color of June 2014 (g minus i 1.57, 1.39 without dust) fits 4,330 to 4,560 degrees. For swollen stars of that kind in Gaia's list, absolute G plus five times the logarithm of the size is 6.22 to 5.91. The partner gives all (11 to 20 kiloparsecs) or only 40% (18 to 31) of the light at G 19.7. Dust: E(B-V) 0.111.
- **What could shift it:** if hot gas still adds blue light in the faint state, the partner is cooler and the peaks come out up to half a magnitude fainter. The star 0.8 arcseconds away (G 20.2) may add light, too. The mark for a nova, set before, was -6 to -9.5: met.
- The peaks, blue magnitudes 9.4 and 9.2, are the page's.

## Where we looked for an earlier orbit

On 30 and 31 December 2026: VSX (VizieR's copy of 18 October), SIMBAD (copy in South Africa), Skydex, other public archives of AI-made findings, four web searches, and two papers with orbits from TESS (arXiv 2603.03539 and 2607.08727, the web pages, not their full tables). None has an orbit for this star. In X-rays ROSAT's and eROSITA's survey lists and the lists of XMM-Newton and Swift have nothing within 2 arcminutes. At this distance that doesn't exclude a quiet black hole.

## Sources

- TESS (NASA, MAST's picture stacks at Amazon), sectors 13, 39, 66, 93 and 104
- NOIRLab Source Catalog, second release (Dark Energy Camera), and Gaia Data Release 4 (ESA/Gaia/DPAC)
- Orbits: Schaefer 2011 (U Sco), Schaefer 2009 (V394 CrA), Schaefer and others 2022 (KT Eri), Álvarez-Hernández and others 2021 (GK Per), Greene and others 2001 (GRO J1655-40). We read the abstracts (for U Sco the paper) and compared the values with VSX. They agree within 0.002 days
- The programs that loaded and measured TESS's pixels aren't attached. They need several hundred megabytes of pictures
