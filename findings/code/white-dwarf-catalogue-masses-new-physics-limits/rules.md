# Main run: rules, written before it (2027-01-02)

Internal labels and notes on writing the entry were taken out of this copy. The sample, changes and pass lines are as written before the run.

## Claim under test
Four papers (arXiv 2301.07645, 2310.06050, 2508.21541, 2612.17622) compare white dwarf mass and radius
pairs with theory. The catalogues they use assign mass through a standard mass-radius(-temperature)
relation applied to a radius fixed by brightness, distance and temperature. Then a departure from the
standard relation cannot show in the (mass, radius) pair.

## Standard relation used
For each catalogue, R_std(M, Teff) and its inverse are interpolated from that catalogue's own published
(Teff, M, R) rows (`catalogue_rows.csv`).
Labels: JE18 (2301.07645), GF21 (2310.06050, 2612.17622), JE23 (2508.21541).

## Test
Artificial stars: M uniform 0.45 to 1.15 Msun, log Teff uniform 6000 to 30000 K, seed 2237, 5000 draws,
stars outside a table are dropped and counted. True radius = R_std x factor, factor = 1, 1.02, 1.05,
1.10, and one mass-dependent case: Nauenberg zero-temperature shape with the limit mass lowered from
1.44 to 1.357 Msun (0.044 Msun per 1% dark matter as quoted by 2612.17622, times 1.88%). This is a
stand-in shape, not that paper's two-fluid model.
Each star becomes bolometric flux and distance, with and without noise (parallax 1%, flux 1%, Teff 2%),
then mass is assigned the catalogue way.
Survival fraction f = (median catalogue radius/standard radius at catalogue mass, planted, minus the same
unplanted) divided by (median planted factor - 1).

## Pass lines (never changed after a run)
- T1 blind: |f| < 0.05 for every planted case and all three catalogues, noiseless and noisy.
- T2 control: with independent masses (true mass with 2% scatter) 0.90 <= f <= 1.10, all cases.
- T3 radius alone: recovered radius change at fixed true star is 0.95 to 1.05 of the planted change.
- T4 mismatched baseline: repeat the pair comparison against a zero-temperature Nauenberg curve instead
  of the catalogue's relation. Report f. If |f| > 0.25 anywhere, the entry must say that the planted
  change can leak into a fit whose baseline differs from the catalogue relation.
- T5 all-sky GF21 scatter: used only if a sample has rows in all 24 hours of right ascension with no hour
  holding more than 15%. Otherwise no number that depends on the GF21 scatter
  appears in the entry.
- T6 eclipsing stars (Parsons et al. 2017 Table 2, M > 0.5, Teff < 40000 K): weighted mean R/R_CO with
  the error multiplied by sqrt(reduced chi-square) when that exceeds 1, reported with and without the one
  star above 1.2. No sample-size scaling factors. No conversion to the four papers' parameters unless a
  real fit of their model supports it.
