Question: automatic orbit catalogues skip stars with a close neighbour. Do stars in ESA's table of resolved pairs hide third stars that show in Gaia's single-visit velocities, with no listed orbit?
Rules set before looking: star in nss_resolved_pair, rv_nb_transits >= 10, parallax > 3 mas, velocity scatter far above normal (rv_renormalised_gof > 4), no orbit in any ESA table, OpenOrbit or exopo.st.
Test: single-visit velocities against a constant and a Kepler orbit, Gaia positions against the same orbit. Claimed only if both agree, or if the velocities alone fix the period.
Checks: velocities against the scan direction and the gap to the neighbour (light of the neighbour can fake shifts), known lists, Skydex.

Set after seeing the first match (135 of 214 stars with an orbit in the positions also fit in the velocities), before the joint fits:
- Joint fit of positions and velocities, companion dark (q = 1), then with q free. q = wobble of the light / motion of the star; q < 1 means the companion gives light.
- Accepted: at least 10 velocities; velocities fit to chi2/dof < 2 with an error floor of 0.3 km/s; positions chi2/dof < 2; constant velocity worse by more than 30; the mirrored orbit (wrong direction of motion) worse by more than 30; next best period worse by more than 15 in total chi2, or within 20% of the best.
