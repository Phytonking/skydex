# Amendments to docs/prereg.md (times come from `git log`)

## A1. Denser list of position references; one code correction
When: after the tie (gate G1) was tried on the first-epoch F277W strips only. No pixel of the later programme had been measured.
Why: the planned references (the control list, sources without F115W signal) left about 30 of the 128 F277W mosaics with fewer than 4 sources.
Change: `refs.py` takes compact, unblended sources of the same first-epoch catalogue with F277W S/N above 40, whatever their F115W brightness;
targets are left out. The limits of G1 are unchanged. Used for all three bands.
Also: `register.py` crashed on stamps without light; such sources are now skipped.
Result on F277W: all 128 mosaics tied, one of them with 7 sources (8 needed) and therefore left out.
This is not counted as the one repair allowed after a failed gate, since a mosaic that fails G1 is only left out and no gate had been run.

## A2. Checks of the faded target: one repair of the measuring code, two descriptions added (after the one look)
When: after the one look. The reading rules (`docs/checks.md`) had been committed before any single exposure was opened, and are unchanged.
- `single.py`: a flagged pixel inside the circle gave no value, and flagged pixels also removed most position references. Flagged pixels are now filled with the
  mean of their good neighbours, alike for the target, the references and the blank places; the number filled inside the circle is listed for every exposure. The
  first run, which had shown part of the pixels, was used for nothing else.
- `extra.py` (how often blank places give the F115W and F150W values; sources near the place in F200W) and `motion.py` (limit on movement) were written after the
  checks had passed. They describe; no check or verdict rests on them.

## A3. What the page leads with
The plan words the result as a count ("N of M testable candidates had faded"). With one faded target the owner of this run chose to lead with that object and to give the
count after it. Claim type and status are those of the plan (new discovery, candidate). "Probable transient, not a distant galaxy" is the plan's wording. The page adds that
the catalogue redshift is uncertain, and that a fading source within a distant galaxy too faint to see is not excluded.

## A4. Corrections after the red team (verdict REJECT: the object holds, eight points on the wording and the rates)
No rule, list, measurement or verdict changed. `robust.py` is new and only describes; the other numbers come from tables made before.
1. The page said "in all 8 single exposures". The plan's check asked only for positive flux. Now: positive in 8, clearly seen in 7, the last F444W exposure at 1.0 sigma.
2. The page said the rates hold for fades "by more than about half". They rest on empty places, so they hold for complete disappearance, as the plan says. This also departs from
   the plan's wording of the result ("had faded by more than half"). The page now gives the effective numbers with a fifth of the light left; `blanks.csv` lets a reader recompute them.
3. The significance depends on the noise estimate. `robust.py` uses four areas and three estimators (1500 places each, minus those within 0.5 arcsec of the source). More than half
   of these twelve values are below 5. The value of the plan's own estimator, fixed beforehand, stays the one that decides; the range is now in the claim.
4. A steady galaxy with extreme emission lines at redshift about 5.1 to 5.2 passes the two-band rule. It was not foreseen in the plan. Limits on its line widths are now on the page.
   Band edges are those used in the Skydex entry `lensed-sn-pairs-rxcj2211-macsj0553-hendrik`, rounded to 0.01 micron; they were not read again from the observatory's own table.
5. The plan names the owner of this run once. In the public copy the name is replaced by "the operator"; nothing else in the plan differs.
6. Eleven of the 75 sources of the first group had been tested by Lyle (Zenodo 10.5281/zenodo.25792649). The page now says so (`lyle_match.csv`, match within 0.5 arcsec).
7. C25-681210 and C25-52860 are lower than every steady source but fail the rule. They are now named and not claimed.
8. The page now says that the share of light left is affected by noise, that the source has zero size in the catalogue, and that nothing is seen at the place of a ground-based
   catalogue galaxy 1.2 arcsec away. Found while checking this: a bright star's diffraction spike passes about 2 arcsec to the east; most F200W entries of `near_2025.csv` at 2.5 to
   2.7 arcsec are light of that spike, not sources.

## A5. Corrections after the first final review (verdict REJECT: four small points)
1. The headline was one character too long for Skydex.
2. Two promises of the plan had been left out of the page without a note: the rate of class B alone, and the marks on targets with published spectra. Both are now given
   (`tested.csv`, columns `z_spec` and `spectrum`, from `spectra.csv`).
3. "The other 64 are new" was too strong: some of them have published spectra. The page now says only that we know of no earlier test of them for fading.
4. The smallest factor of the drop counted only the error of 2025. It now counts the errors of both years.
Also: the limits of the two other groups are called one-sided, and the earlier use of the line-galaxy argument (COS-z13-2 entry) is credited.
A spot 2.7 arcsec east of the source is brighter in F356W in 2025 than the steady value there in 2023. It lies on the diffraction spike of 2025.

## A6. Corrections after the second final review (verdict REJECT: two statements about earlier work, one label)
1. Franco+ 2026: the page said that their list has 123 galaxies above redshift 11 and that C25-62770 is probably in it. The saved paper (version 2) says 14, prints 10, and
   C25-62770 is probably not among them. The wrong number came from our prior-claim notes, not from the paper. Our groups A and B are our own, looser selection.
2. Lyle's census: the page left out that the known transient AT 2022aews is among the sources tested there.
3. The label of this file was out of date.
Also, from the same review: the drop depends on the size of the circle. `robust.py` now measures it in circles of 0.10 to 0.20 arcsec with a second set of blank places. At the
planned 0.15 arcsec the second set gives 4.4 to 4.7 sigma, so the page now counts 15 noise estimates instead of 12. The wider circle falls well short of our limit and the
smaller one is well above it. This is now in the claim. The plan's circle and rule still decide.
The redshift range of the source is now read from the catalogue table (`redshift.csv`), and the blind reader's answer moved from the claim to the body.

## A7. Corrections after the third final review (verdict REJECT: one wording fault in three places)
The owner allowed these corrections and a fourth review, one more than planned. No measurement, rule or verdict changed.
1. `bands.csv` was described as holding "every filter and year". It holds the seven Webb near-infrared images we used.
2. The claim said "there are only two dates". We measured only two dates; other public images exist.
3. The page now says that Hubble and Webb mid-infrared images whose footprints cover the place were not measured. `docs/checks.md` limits check 4 to certain Webb near-infrared
   filters and does not say what that leaves out. Only the archive's footprints were read, so some of these images may miss the place.
Also, from the same review: "clearly seen in 7" exposures is now "above 2.5 sigma in 7", the limit that `verify.py` has used since A4. The program number given for the
transient search of the Space Telescope Science Institute is removed: the saved proposal 9372 is that team's follow-up of one supernova found by subtracting these images, not
the search itself.
