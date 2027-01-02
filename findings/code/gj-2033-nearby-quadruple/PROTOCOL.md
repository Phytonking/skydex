Question: in ESA pairs pulled far too hard for two stars (total minimum mass > 2.2 x expected), one star must be moved by its own hidden companion. Can its orbit be measured from the single visits, and how heavy is the companion?
Rules set before looking: parallax > 6.5 mas, pull > 8 sigma on a star, separation > 0.4" (less blending). Fit each star: straight path, curve, Kepler orbit (0.1-12 yr). Orbit counted if F > 30 against the curve, period < 1.5 x time span, and the best other period is clearly worse.
Companion mass from the orbit size, assuming it gives no light, with the star's mass from brightness.
Checks: partner star shows no such orbit; scan-angle blending terms; ESA orbit tables; Skydex; SIMBAD; WDS.

Changes: 128 stars passed the first cut. ESA already lists orbits for most of the best ones, with the same periods. GJ 2033 was picked out because both of its stars are pulled and star B has no orbit in ESA's tables.
Scripts import each other under their old names: search_orbits.py is b.py, fit_gj2033.py is f.py.
