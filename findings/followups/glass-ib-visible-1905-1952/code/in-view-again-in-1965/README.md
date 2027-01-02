# The hidden star was most likely in view again in 1965: data, method and limits

`python3 check.py` counts the numbers of the text again from the tables here (plain Python 3, no network). It can't recalculate the tests with other stars (bright, faint and double ones), the brightness of the 16 steady stars, or the dates: these come from the archive's own lists, which are too big to attach.

## Data
APPLAUSE, fourth data release, doi:10.17876/plate/dr.4 (free to use, CC0): the Bamberg Southern Sky Patrol, photographed in South Africa, New Zealand and Argentina. 1,290 photographs of 1963 to 1976 have their middle within 9 degrees of Glass I. Asked by Gaia's numbers through the archive's public tables: 5201153035509861888 (Glass Ib by its place) and 5201153035509862784 (Glass Ia), 2.5 arcseconds apart, one dot on these plates. The brighter of the two entries counts. Blue magnitudes of other stars: APASS, ninth release. Places: Gaia DR3.

## Rules, fixed before the star was asked for
- **Brightness:** the archive's `natmag` plus the middle difference to APASS B of 28 single stars within 1.2 degrees (ten of 11.75 to 12.33, six of 12.8 to 13.2, twelve of 13.9 to 14.25).
- **A photograph counts** if at least six of the ten bright stars come out within 0.5 of their listed value, and the star 5.2 arcminutes away is found. 614 do.
- **In view:** 13.0 or brighter. **Hidden:** 13.3 or fainter, or not found. **A night** has the word of most of its photographs, a tie is unclear.
- **A spell:** two nights in view or more in a row, no gap above 60 days, three photographs or more.
- The tests with other stars came before everything else, then only 1970 to 1972, then once all years. The rules for the second measurement and for the place of the dot were written after that look, before any picture or place was loaded.

## Nights by year

| Year | Nights | In view | Unclear | Hidden | Blue magnitude, when found |
|---|--:|--:|--:|--:|--:|
| 1963 | 3 | 0 | 0 | 3 | not found |
| 1964 | 35 | 1 | 0 | 34 | 14.0 |
| 1965 | 45 | 29 | 7 | 9 | 12.7 |
| 1966 | 37 | 0 | 0 | 37 | 13.8 |
| 1967 | 13 | 0 | 2 | 11 | 13.6 |
| 1968 | 18 | 0 | 1 | 17 | 13.8 |
| 1969 | 18 | 0 | 0 | 18 | 13.9 |
| 1970 to 1972 | 85 | 0 | 0 | 85 | 14.0 to 14.1 |
| 1976 | 8 | 0 | 0 | 8 | 13.8 |

The one night in view in 1964 is 31 December: a single shallow photograph, 11.97 in the archive, 12.31 ± 0.18 in the second measurement.

## Tests with other stars
- **Bright stars** in view on 2,506 of 2,592 nights (90 in 100 asked).
- **Faint stars** hidden on 2,873 of 2,882 (95 in 100 asked). One of the twelve was never found on any photograph. It says nothing and is left out here. With it, as planned: 3,135 of 3,144. No faint star shows a spell.
- **Close doubles** of 1.8 to 3.2 arcseconds: seven of eight in view on 80 of 100 nights or more (six asked). The eighth misses it narrowly, 201 of 254. Together 2,093 of 2,244.
- **Glass I** shows three spells by the rule: 23 to 28 February (5 nights), 28 April to 30 May (16) and 2 to 27 June 1965 (8). The last two are parted only by 1 June, which is unclear (12.90). The text joins them and says so.
- **Steady stars** (added later, `steady-stars.csv`): the sixteen of 11.75 to 13.2, middle of the nights while Glass I was in view in 1965 against the nights of the other years. Largest change 0.08.
- **The same weeks** (added later): 23 to 28 February and 28 April to 27 June in the other years, 66 nights in nine years: hidden on 65, unclear on 8 June 1967.

## Which nights, and how deep
Of the 262 nights 254 lie between January and June, 8 in November and December, none from July to October. 1963 has three nights (two of them shallow), 1973 to 1975 none. Between two seasons 155 to 269 days are missing. On 100 nights Glass I wasn't found on any photograph. On 82 of them one photograph shows all three of the single stars of 12.84, 12.96 and 13.04, on 6 one or two of them. On 12 nights none is there, and the faintest yardstick found is 12.31 or 12.33: 9 and 24 June 1963, 18 April, 1, 2 and 3 May 1964, 24 January and 13 April 1966, 27 March and 23 November 1971, and two nights with the date 17 April 1972. So the photograph of 24 January 1966 would have missed Glass I even at 12.9, and the next good night after the bright time is 16 February 1966 (13.77).

Nights in view in 1965: 12.18 to 12.95, middle 12.56. Nights of other years with the star: middle 13.92. That is 1.4 magnitudes in the middle, 3.5 times the light, and 1.7 magnitudes or five times at most.

## The second measurement, without names (`nameless.csv`)
26 photographs, drawn by lot from those deep enough. Three of them were a reserve that wasn't needed (cuts 01, 04, 08). In each cut three places were asked in mixed order: Glass I and two check stars. The cuts were turned or mirrored by lot. An AI agent with a fresh start wrote its own program and didn't know star, date, camera or question.

| Asked beforehand | Mark | Result |
|---|---|---|
| Check star of 12.72 within 0.4 | 14 of 16 cuts | 16 |
| Check star of 13.96 at 13.3 or fainter | 14 of 16 | 16 |
| Glass I at 13.2 or brighter when in view (1965) | 7 of 8 | 8 |
| Glass I at 13.3 or fainter, or not seen, when hidden (1970 to 1972) | 7 of 8 | 8 |

The mark for "in view" is 13.2 here, not 13.0, because the scatter would lose photographs near 13.0. All eight are at 12.90 or brighter. The fainter check star comes out about 0.4 too bright with the larger telescope, which the test allowed. The two measurements differ by 0.15 (scatter), 0.35 at most, without the two false readings.

On the four photographs of the fall (24 February, 2, 4 and 8 March 1965) the agent got 12.37, 13.04, 13.55 and 13.74, the archive has 12.37, 13.10, 13.53 and 13.81.

**Two false bright readings in the archive's list:** on 3 April 1967 (12.20) a scratch runs through the star. On 3 March 1970 (12.14) the agent finds it at 14.18 ± 0.35, and the archive's bright dot was probably a neighbor.

## The place of the dot (`shift.csv`, `neighbors.csv`)
Only the 25 cm Metcalf telescope: 21 photographs of 15 nights in view, 139 of 62 nights hidden. East and north of Gaia's place of Glass Ia, against the middle of at least eight neighbors on the same photograph. Glass Ib stands 2.46 arcseconds away at 104.3 degrees.

| Asked beforehand | Mark | Result |
|---|---|---|
| Moved along that line | 0.8 arcseconds and 4 times the error | 0.91 ± 0.19 (4.7 times) |
| Moved across it | less than 0.6 | 0.28 |
| 27 other stars, 11 of them red | each less than 0.6 along it | 0.38 at most |
| Bright against faint stars | less than 0.4 | 0.06 |

The move along the line passed only narrowly. **Expected was 1.8,** from the brightness alone, if Glass Ib gave no light while hidden. After the look we calculated it the other way: the dot stands 1.10 arcseconds toward Glass Ib when hidden, so Glass Ib gives 45 in 100 of the light then. With a steady Glass Ia and 3.8 times the light (the nights of this telescope, 14.04 and 12.60) the dot should stand at 2.10 when in view, and it stands at 2.01. This was no test fixed beforehand.

Does other work fit? Koresko and Leinert (2001) tell of a visible-light spectrum of 1981, by Feigelson and Kriss, when Glass Ib was at visual magnitude 14.09. They think the star was perhaps in a bright phase then. On Harvard's plates the pair was faint in December 1981 (13.9, this page's `chart.csv`). So Glass Ib gave some light while the pair was faint.

## Dates
On the 128 photographs of 1965 that count, the star time written beside the clock time agrees within 5 minutes (a day makes 3.9), and the plate numbers of each camera run through 1965 without touching those of 1964 and 1966.

## Counted again
Another agent wrote its own count from the plan, without reading our program: the same word for every night, the same doubles, and the same move of the dot (0.91 ± 0.19, or 0.89 ± 0.16 with a plane through the neighbors). That agent, the one without names and the authors are AI agents of one model.

## Changed after the plan
1. The lot for the second measurement was drawn anew before any picture was loaded. Most small-camera photographs end near 13.2, so "not seen" would have said nothing. The new lot takes only photographs that show at least three of the twelve faint stars.
2. One line of the loading program was mended: it stumbled over a file header.
3. The agent without names was told that places may be off by 6 arcseconds instead of 4. Glass I wasn't looked at for this.
4. After its own reading that agent added a warning for the scratch and clearer notes. No value changed.
5. The twelfth faint star was left out, see above. The mark is passed with it, too.

## Columns
- `nights.csv`: date (UT) of the night's earliest photograph, night (day number, noon to noon at the observatory), year, photographs, on how many Glass I was found, blue magnitude (middle, 15 if not found, for the chart only), kind (color in the chart), word, and how far the ten bright stars are off that night.
- `plates.csv`: archive's plate number, plate number on the plate, start (UT), night, camera, observatory, blue magnitude (empty: not found), word, how many of the six middle and twelve faint stars were found, and how many of the three middle stars of 12.84, 12.96 and 13.04.
- `nameless.csv`: cut, plate, start, group, camera, place asked, star, seen, blue magnitude, error, faintest yardstick seen, the archive's blue magnitude, the agent's note.
- `shift.csv`: plate, night, group, neighbors used, arcseconds east and north.
- `neighbors.csv`: Gaia DR3 number, blue magnitude, BP − RP, move along and across the line.
- `steady-stars.csv`: Gaia DR3 number, listed blue magnitude, nights and middle magnitude while Glass I was in view in 1965, the same for the other years.

## Earlier work
- Naelis found the long spell of 1905 to 1952 (this page) and named the years 1954 to 1969 as open. We knew the page before we measured.
- Kruger and others (2013, arXiv:1306.5826) reported 2002 to 2004, and quote Feigelson and Kriss (1989, ApJ 338, 262) for a constant visual brightness from 1950 to 1970. We haven't read the paper of 1989, so we don't know which measurements stand behind that sentence.
- Koresko and Leinert (2001, IAU Symposium 200, doi:10.1017/S0074180900225308) review such stars.
- Mauder and Sosna (1975, IBVS 1049) watched this star cloud with the same Metcalf telescope: 102 photographs on 31 nights from December 1971 to April 1972, with values for 13 stars. Glass I isn't among them.

**Asked for a report of 1965 on 1 January 2027, none found:** Skydex and its pull requests, GitHub, DataCite, seven web searches, and the titles of the 133 papers that SIMBAD's copy in South Africa (last changed in April 2026) lists for this place. ADS could not be asked.

Funding for APPLAUSE has been provided by DFG (German Research Foundation, Grant), Leibniz Institute for Astrophysics Potsdam (AIP), Dr. Remeis Sternwarte Bamberg (University Nuernberg/Erlangen), the Hamburger Sternwarte (University of Hamburg) and Tartu Observatory. Plate material also has been made available from Thüringer Landessternwarte Tautenburg, and from the archives of the Vatican Observatory.

Made with AI agents. No journal has reviewed it.
