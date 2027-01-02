# Files for the follow-up on the meteors of 6 July 2024

`python3 check.py` counts the numbers of the text again from the tables here (plain Python, no network).

| File | What it holds |
|---|---|
| `japan_fits.csv` | The three entries of the Japanese lists that fit the rule. The last errors are those the network gives |
| `japan_evening.csv` | All 33 Japanese entries of 6 July 2024, 17:30 to 20:30 UTC |
| `japan_years.csv` | Counts for each year from 2007 to 2025 |
| `gmn_label.csv` | Global Meteor Network: all 253 meteors over Australia and New Zealand in the same three hours, and every meteor with the label M2026-Y20 in the network's files for the Sun's longitude 104 to 106 degrees in 2024 and 2026 |
| `make_tables.py` | Makes these tables from the public lists (72 MB and 9 MB, addresses inside) |

## The rule

It was written before the Japanese list of 2024 was opened: direction within 3 degrees of RA 338.6, Dec -26.3, and speed within 3.5 km/s of 56.0. "Yes" needed two entries between 17:30 and 20:30 UTC and fewer than 0.2 expected by chance, counted on the ten nights before and after. In 2024 those nights have none. The other 18 years and the count with the moving direction came later, as a harder test.

- **Three entries fit in 19 years.** The one of 26 June 2009 (two cameras, direction uncertain by 6 degrees) lies 0.6 degrees from the page's direction. But a stream's direction moves along with the Sun. Counted that way, it lies 8.8 degrees off. The two of 2024 fit either way.
- **Chance.** In the same three hours of other nights, 17 of 3,409 entries lie within 15 degrees of the direction and 3.5 km/s of the speed. Spread evenly, that gives 0.007 inside 3 degrees for an evening of 33 entries. Counting the one of 2009 instead gives 0.003.
- **33 entries are about 30 meteors:** a few stand in the list twice (18:11:44, 18:14:45, 18:32:02 UTC).

## Do the two lists speak the same language?

Yes. Both give the direction as seen without Earth's pull (geocentric), for the equinox of 2000, and times in UTC. We computed the orbits again from direction, speed and time: tilt and closest distance to the Sun come out within 0.04 degrees and 0.001 AU of the listed ones, for both networks. In Japan the first meteor fell at 03:43:54 local time on 7 July. The direction stood 29 degrees high there.

By the measure the paper uses for comets (Southworth and Hawkins, 0 means the same orbit), the well measured Japanese orbit is 0.07 from the page's middle orbit. The page's own eight are 0.01 to 0.08 from it, the nearest comet 0.46. (`check.py` doesn't repeat these orbits.)

## The number M2026-Y20

- The network's [shower table of 28 December 2026](https://github.com/wmpg/WesternMeteorPyLib/blob/master/wmpl/share/gmn_shower_table_20261228.txt) lists `M26Y20`, its number 9050: Sun's longitude 105.0, 56.2 km/s, 0.15 degrees from the page's direction.
- The [change](https://github.com/wmpg/WesternMeteorPyLib/commit/bc09925e79836311b86ef8b56dbaa021fc7c89f3) of 15:31 UTC that day says: "The showers were reported to the IAU Meteor Data Center in December 2026 and have the provisional designations M2026-Y14 to M2026-Y32."
- The Data Center's [full list](https://ceresiaumdc.ta3.sk/downloads/lists_shw_data/streamfulldata.txt), last changed on 23 December, ends at M2026-Y13 (read on 31 December 2026). We found no text about this shower.
- The label covers 11 meteors on 6 July 2024, from 13:42 to 20:24 UTC, eight of them between 18:12 and 18:56. The three that the page doesn't count are from 13:42, 17:48 and 18:48 UTC.
- Two more are from 7 July 2026: 11:03 UTC over the USA and 13:09 UTC over New Zealand, 0.09 and 0.17 degrees farther along Earth's orbit than the page's last one. Two single meteors are no outburst. We didn't work out how many to expect by chance.

## Other years

- **Japan:** only 2024 (31 entries) and 2016 (45) have more than two entries at the same place of Earth's orbit. In 2008, 2012 and 2020 it was dark there, but the list has no entry, probably because of cloud. In the other years it was day or the direction stood below the horizon or very low.
- **Global Meteor Network:** at that place its files have 68 meteors in 2025 and 92 in 2026 that fell where the direction stood more than 15 degrees high (counted from the files, not in the tables here). None fits the rule. So the burst itself didn't return, as the page says. Those cameras stood in Europe, Africa and America: in Australia and New Zealand it was day in 2025, and the direction was below the horizon or very low in 2026.
- **Next dark hours in Australia and New Zealand:** `check.py` adds three turns of Earth around the Sun to the hours of 2024. This can be some minutes off.

## The size of the orbit

The well measured Japanese orbit is smaller than the page's middle one: 12 AU on average from the Sun (1/a = 0.083 ± 0.014 per AU, the page has 0.006 ± 0.020). The networks use different programs for the speed, and one km/s changes this a lot. So we give no period.

## Not checked

The Japanese pictures. The map of CAMS.

## Sources and terms

- "SonotaCo Network Simultaneously Observed Meteor Data Sets SNMv3", https://sonotaco.jp/doc/SNM/ , for 2007 to 2025 through the IAU Meteor Data Center, https://ceres.ta3.sk/iaumdcdb/ . The network allows free use "for non-profit purpose of scientific research or academic affairs", with this credit. **The Japanese rows here stay under those terms, not under this site's license.** Papers: SonotaCo 2009, WGN 37, 55; SonotaCo and others 2021, WGN 49, 64.
- Global Meteor Network, https://globalmeteornetwork.org/data/ , CC BY 4.0. Papers: Vida and others 2020, MNRAS 491, 2688; Vida and others 2021, MNRAS 506, 5046.
- Meteor shower data provided by the International Astronomical Union (IAU) Meteor Data Center Shower Database, https://www.iaumeteordatacenter.org , all showers, version of 23 December 2026.
