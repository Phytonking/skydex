# Plan, fixed before any target is measured on the later images

The commit hash and time of this file come from `git log`.

## Question
How many very distant galaxy candidates of COSMOS-Web (JWST 1727, January 2023 to May 2024) had faded by the time COSMOS-3D (JWST 5893,
November 2024 to May 2026) imaged the same sky, and so were not galaxies but supernovae or other transients?

## What was known before this plan
- COS-z13-2 has faded (Skydex entry `cos-z13-2-vanished-jwst-transient`). It is the positive control and is left out of every count and rate.
  Its published properties were seen while the classes below were chosen, and class D was shaped to contain objects like it.
- A fade census exists already: Lyle, Zenodo 10.5281/zenodo.25792649 (30 December 2026), 457 targets in several fields, 1 of 254 faded
  (COS-z13-2). It holds 22 of the named COSMOS-Web candidates and compares 21 of them with the same F356W images; that 15 of them were
  called steady was seen before this plan. This work is therefore NOT the first such census and NOT the first contamination rate; what is new
  is the much larger COSMOS2025 list (classes A, B, C, D).
- Prior-claim check of 2 January 2027 (two fresh readers, on an earlier and smaller list): no other test of this kind found. NOT checked: the
  Transient Name Server, where the STScI team searching COSMOS-3D (proposal 9372) reports. Every object that fades gets its own full check,
  and none may be called new until its position has been compared with that server's list.
- Some targets have published spectra (`spectra.csv`). They stay in the sample, which is photometric, and are marked. Published later
  photometry of 12 targets was set aside unread by the reader who found it.
- From the later programme only headers were read (size, sky position, date, exposure time). No pixel.
- First-epoch catalogue values were used to build the list and to see how many targets are bright enough.

## Targets (`targets.py`, from first-epoch data only; numbers are those on COSMOS-3D F356W)
- A (143): F115W dropouts with catalogue redshift above 8. B (28): F150W dropouts above redshift 11. Both are OUR copy of the cuts of
  Franco+ 2026 applied to the open COSMOS2025 catalogue, not the authors' own list, which was not found published.
- N (20): candidates named in Casey+ 2024 and Franco+ 2024 that are not in A or B. Mostly done before by Lyle.
- D (737): compact sources (radius below 0.1 arcsec) with no F150W signal (below 2 sigma) and F150W-dropout colours, whatever redshift or star
  flag the catalogue gives. The catalogue puts many published candidates at low redshift or at none, so a class cut by redshift would miss them.
- C (489): every other source of the extract with catalogue redshift above 8.
- Expected steady brightness above 30 nJy (A, B) or 36 nJy (C, D); no limit for N.
- PRIMARY sample: A, B and N together; B also alone. SECONDARY, always given apart: D and C. D is not a list of published distant galaxies:
  most of it is probably ordinary galaxies, and a faded member is called a transient, not a false distant galaxy.

## Measurement
- Strips of 26 rows each side of a target, science layer only, by byte range (F277W, F444W, F356W; 4.5 GB; stop and ask the operator above 5 GB).
- Flux in a circle of radius 0.15 arcsec at the catalogue position; sky from a ring of 0.70 to 1.25 arcsec; point-source factor from the official
  aperture table. No recentring. Noise from up to 400 places on the same strip. Same code for both epochs.
- Each mosaic is tied to the catalogue positions with compact catalogue sources (shift and rotation).
- Several mosaics of one filter: weighted mean.
- Steady-source value at F356W: the straight line between F277W and F444W.

## Rule (`RULES.json`)
A source counts as faded if BOTH hold:
1. steady-source value minus F356W is at least 5 sigma (noise of both epochs);
2. F356W plus 2 sigma is below half of the SMALLER of F277W and F444W (so a line or a break in one band cannot do it alone).

A target is testable if F277W and F444W are each at least 4 sigma and their steady-source value at least 7, and if the rule fires at half or
more of ten nearby places on the same strip (the target's own first-epoch flux against the later flux of those places). The sum of these shares
is the effective number of targets. This measures complete disappearance; partial fading is found less often.

## Gates, in this order, before any target's own later flux is read
- G1: each mosaic tied with at least 8 sources, scatter at most 0.05 arcsec; a mosaic that fails is left out.
- G2: control sources (same catalogue extract, not in the target list): median F356W over steady-source value between 0.85 and 1.15.
- G3: at least 500 testable controls, and at most 1 per cent of them counted as faded. Any that are get the same checks as a target: they could
  be real transients, and are then reported as such, apart.
- G4: at least 60 testable targets over all classes.
- G5: COS-z13-2 is counted as faded by the unchanged code.

If a gate fails: one documented repair at most, written as an amendment; a second failure ends the run.

## Checks on each target that fades (all must hold to be called a candidate)
1. Real at first epoch: seen in the single exposures of both F277W and F444W, at a fixed sky position, not on flagged pixels.
2. Later image sound there: valid pixels, neighbours recovered at their expected brightness.
3. Not moved: no new compact source within 2 arcsec in the later image (cold brown dwarfs).
4. Other public epochs at the position, if any, agree.
5. Cut-outs judged blind by a fresh reader, mixed with steady controls and blank places, with the reading rule written first.
6. No published spectrum that shows a steady galaxy there.

## Wording fixed now
- One or more of A, B, N pass: "N of M testable COSMOS-Web candidates at photometric redshift above 8 had faded by more than half when JWST
  looked again; they are probable transients, not distant galaxies" (new discovery, status candidate; the faded objects are named). No
  supernova type and no redshift is claimed.
- One or more of D or C pass: "N compact COSMOS-Web sources had faded by more than half" (same label), given apart from the primary sample.
- None passes: "None of M testable candidates had faded by more than half", with the 95 per cent upper limit from the effective number (null result).
- Rates carry exact binomial 95 per cent intervals on the effective number, for the primary sample and for class B.
- A rate is for targets bright enough to test, and for the time between the two visits, which differs from target to target.

## Left out from the start
Targets outside COSMOS-3D, targets too faint to test, fading by less than half, and sources the catalogue extract never contained (six of the
30 named candidates are not in it; they enter by their published positions).
