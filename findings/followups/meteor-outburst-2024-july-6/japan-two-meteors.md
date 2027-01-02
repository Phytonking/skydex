---
parent: meteor-outburst-2024-july-6
id: japan-two-meteors
title: "Japan's network recorded two meteors of this outburst, and it now has a number: M2026-Y20"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-02"
summary: "The SonotaCo network has two meteors from the same direction at nearly the same speed, inside the page's two hours. One is well measured, one roughly. Since 28 December 2026 the Global Meteor Network lists the stream as M2026-Y20."
evidence:
  - label: "Japan, 6 July 2024, 18:43:54 UTC"
    value: "RA 338.4 ± 0.4, Dec -26.1 ± 0.1, 54.9 km/s"
  - label: "Japan, 19:04:10 UTC, roughly measured"
    value: "RA 338.2 ± 5.9, Dec -26.0 ± 4.3, 53.9 km/s"
  - label: "Expected by chance that evening"
    value: "0.007 of 33 entries"
  - label: "Global Meteor Network's label M2026-Y20"
    value: "11 meteors on 6 July 2024, all eight of the page among them"
reproduce:
  command: python3 findings/followups/meteor-outburst-2024-july-6/code/japan-two-meteors/check.py
  data_inputs: "The attached tables are enough. They come from the SonotaCo Network Simultaneously Observed Meteor Data Sets SNMv3 (free for non-profit research) and the Global Meteor Network (CC BY 4.0)"
  files:
    - path: findings/followups/meteor-outburst-2024-july-6/code/japan-two-meteors/README.md
      label: "Files, rule, sources, terms and what isn't checked"
    - path: findings/followups/meteor-outburst-2024-july-6/code/japan-two-meteors/check.py
      label: "Counts the numbers again (plain Python)"
    - path: findings/followups/meteor-outburst-2024-july-6/code/japan-two-meteors/make_tables.py
      label: "Makes the tables from the public lists"
    - path: findings/followups/meteor-outburst-2024-july-6/code/japan-two-meteors/japan_fits.csv
      label: "The three Japanese entries that fit the rule"
    - path: findings/followups/meteor-outburst-2024-july-6/code/japan-two-meteors/japan_evening.csv
      label: "All 33 Japanese entries of that evening"
    - path: findings/followups/meteor-outburst-2024-july-6/code/japan-two-meteors/japan_years.csv
      label: "Japanese counts, 2007 to 2025"
    - path: findings/followups/meteor-outburst-2024-july-6/code/japan-two-meteors/gmn_label.csv
      label: "Global Meteor Network, same hours, with the label"
---

**A second network recorded this outburst, too. Japan's SonotaCo network has two meteors from the same direction at nearly the same speed, 20 minutes apart and inside the two hours Sumeet Badgujar found.** One is well measured, the other only roughly. The stream now has a number, too: M2026-Y20.

| | The page's eight | Japan, 18:43:54 UTC | Japan, 19:04:10 UTC |
|---|---|---|---|
| Direction (RA, Dec) | 338.6, -26.3 | 338.4 ± 0.4, -26.1 ± 0.1 | 338.2 ± 5.9, -26.0 ± 4.3 |
| Speed, km/s | 54.5 to 56.7 | 54.9 | 53.9 |
| Closest to the Sun, AU | 0.176 to 0.195 | 0.171 ± 0.005 | 0.16 ± 0.08 |
| Tilt of the orbit, degrees | 117 to 122 | 119.1 ± 0.5 | 117 ± 13 |
| Cameras | 2 to 6 | 3 | 2 |

Japan is thousands of kilometers from the page's cameras, so these are two more meteors.

**Could it be chance?** Hardly. We wrote the rule before opening the list: within 3 degrees and 3.5 km/s of the page's values. In 19 years, the list has 9,967 entries around this date. Only one other fits, on 26 June 2009. A real stream's direction moves with the Sun, and counted that way it lies 9 degrees off. For an evening of 33 entries, chance gives about 0.007. The share fits, too: 2 of 33 in Japan, 10 of 253 over Australia and New Zealand.

**The number.** The Global Meteor Network [added the stream](https://github.com/wmpg/WesternMeteorPyLib/commit/bc09925e79836311b86ef8b56dbaa021fc7c89f3) to its own table on 28 December 2026, as "reported to the IAU Meteor Data Center". Its label covers 11 meteors of 6 July 2024, all eight of the page among them, and two single ones of 7 July 2026. The Data Center's public list of 23 December doesn't show it yet, so the page's check was right. "Match no listed shower" could now name M2026-Y20. We don't know who reported it.

**Other years.** Japan has one more useful year, 2016: 45 entries at the same place of Earth's orbit, none from this stream. At the share of 2024 we'd expect three, so this is only a hint. Australia and New Zealand next reach it at night on 7 July 2027, about 12:40 to 14:50 UTC.

**What this doesn't show.** Two meteors are few, and the network doesn't check its entries by hand. Nothing here is new about the comet. CAMS has its own cameras in the south and could say more. We didn't count its map.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
