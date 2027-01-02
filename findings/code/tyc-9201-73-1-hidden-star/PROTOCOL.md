Question: in ESA pairs pulled far too hard for two stars (total minimum mass > 2.2 x expected), one star must be moved by its own hidden companion. Can its orbit be measured from the single visits, and how heavy is the companion?
Rules set before looking: parallax > 6.5 mas, pull > 8 sigma on a star, separation > 0.4" (less blending). Fit each star: straight path, curve, Kepler orbit (0.1-12 yr). Orbit counted if F > 30 against the curve, period < 1.5 x time span, and the best other period is clearly worse.
Companion mass from the orbit size, assuming it gives no light, with the star's mass from brightness.
Checks: partner star shows no such orbit; scan-angle blending terms; ESA orbit tables; Skydex; SIMBAD; WDS.

Later additions, made after the first orbit fits:
- Gaia's single-visit velocities (ESA archive, EPOCH_PARAMETERS_RVS_SINGLE) and, for TYC 9201-73-1, one GALAH velocity and the long-term motion from Tycho-2.
- A test of light from the neighbour (neighbour_light_test.py). A third candidate, Gaia DR4 3450891666969533696, failed it and is not claimed.
- A fourth, Gaia DR4 2586345506544833792, turned out to have an orbit in ESA's table rvs_two_body_orbit and is not claimed.
Names in the scripts: `b` is orbit_search_functions.py, `f` is mass_function.py, `n` is velocity_functions.py, `o` is fit_positions_and_velocities.py.
