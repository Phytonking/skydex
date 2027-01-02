# Weighing close pairs by their pull (written before fitting, 2027-01-02)
Sample: all DR4 pairs (parallax > 9.3, 0.15 to 3 arcsec, same distance, bound) that are not in nss_resolved_pair, with an expected pull above 0.5 mas/yr^2 for 0.15 Suns.
Measure: 7-parameter fit to the visits of each star, blended visits removed, error floor 0.3 mas or larger so that chi2/n = 1.
Detection: acceleration at 5 sigma or more, AND its direction within 3 sigma (and 20 degrees) of the direction to the companion. The direction is not used in the fit, so it is the test. Number expected by chance = accelerations at 5 sigma x 40/360.
Lower mass: a r^2 / 4 pi^2, sky-projected. Control: pairs that are in nss_resolved_pair with an acceleration solution.
Masses only if the curve survives: halves of the data, visits with a gap above 0.2 arcsec along the scan, and a comparison with the mass expected from brightness (Mann et al. 2019 type relation in G).
Novelty: WDS orbits (ORB6), SIMBAD, Gaia nss tables.

Changes made after the first fits:
- The list of weighed pairs became the control for a second question: does any companion weigh more than its light allows? EC 19249-7343 was the strongest case.
- For the chart the pull had to be found at 8 sigma or more, with its direction within 12 degrees or 3 sigma (at most 30 degrees).
- The masses expected from brightness are interpolated from a hand-made table based on well-known nearby red dwarfs, good to about 20%.
- Orbit fit: visits of the faint star that are really visits of the bright star were removed by their position. A first attempt kept some of them and gave impossible masses.
