# Second run: rules, written before that run (2027-01-02)

File names below follow this folder. The sample, changes, statistic and pass lines are as written before the run.

## Code and data
Separate code (`second_run.py`), not importing `experiment.py`. Relation rows: `catalogue_rows.csv`. Rows split in random halves per seed: A assigns
mass, B is the curve compared against. Catalogue methods as described in the saved quotes: JE18 mass from
(Teff, radius); GF21 mass from the model whose radius gives the observed flux, then log g, then R from M
and log g; JE23 mass and log g from luminosity and temperature, then R from M and log g.

## Sample
20,000 draws per seed, seeds 91117, 40423, 58831 (none used in the main run). M uniform 0.45 to 1.15 Msun,
log Teff uniform 6000 to 30000 K. Noiseless, and noisy (parallax 1%, flux 1%, Teff 2%). Independent mass:
true mass with 2% scatter.

## Planted changes (factor on the true radius)
As in the main run: 1.02, 1.05, 1.10, lower limit mass (Nauenberg 1.357 over 1.44).
New: 0.97 (smaller radii); mass ramp 1.01 + 0.08 (M - 0.45) / 0.70; temperature ramp
1.02 + 0.04 log(T/6000) / log 5.
3 catalogues x 2 noise settings x 7 changes x 3 seeds = 126 runs.

## Statistic (fixed now)
For each star: f_i = (e_i planted - e_i unplanted) / (factor_i - 1), same noise draws, where
e = catalogue radius / curve B radius at the mass used - 1. The run's value is the median of f_i over the
stars finite in all variants.

## Pass lines (never changed after a run)
- P1 control: with independent masses, 0.95 <= median f_i <= 1.05 in every run.
- P2 claim: with catalogue masses, |median f_i| < 0.01 in every run.
- P3 null: no planted change, second independent noise draw (noisy setting). Median over stars of
  (e_i second - e_i first): |value| < 0.35 percentage points with independent masses and < 0.05 points with
  catalogue masses, every catalogue and seed.
Any failure is reported as a failure; no other statistic can replace these.

## Reported for information only (not pass lines)
Median of |f_i| and its 90th percentile; the main run's median-minus-median statistic and the ratio
mean(factor - 1) / median(factor - 1), to explain the 112 to 115%; survival against a zero-temperature
curve; the share of each catalogue's rows above 1.15 Msun; eclipsing star means.
