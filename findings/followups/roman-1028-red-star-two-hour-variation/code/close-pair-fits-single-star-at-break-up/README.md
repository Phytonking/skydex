# Files

| File | What it is |
|---|---|
| `f129_own_photometry.csv` | The star in all 72 F129 images: mid-exposure time, brightness relative to the comparison stars, and whether the point was used |
| `f129_used.csv` | The 59 used points, for the chart |
| `f129_comparison_stars.csv` | 34 comparison stars of similar brightness, measured the same way |
| `f087_raw_ramp_photometry.csv` | The star in 15 F087 exposures, scaled to 1 within each detector |
| `check.py` | Recomputes every number in the text. `python3 check.py models` also fits the orbit models |
| `roche.py` | The model of a tidally stretched pair |

# Method

**F129.** Calibrated Level-2 images of Roman program 1028, detector WFI02, 20 and 21 October 2026. Aperture of 3 pixels radius around the catalogue position, sky from a ring of 9 to 16 pixels. The star is divided by the median of the steadiest comparison stars on the same detector. The first 2.3 hours are not used: the detector showed fading afterglow everywhere and the sky level was still falling.

**F087.** Visit r0102814018001 has only raw Level-1 ramps (one read every 3.16 s). For each pixel we took the differences between reads, removed the shift common to all pixels, dropped differences more than five times the scatter from the median (particle hits), and averaged the rest. No flat field was applied. That is why each detector is scaled on its own and only changes within a detector count. The three 60-second exposures were left out.

**Break-up limit.** Roche model of a rotating star: at the limit the equator is 1.5 times the polar radius, so the period is 2π (1.5 R)^1.5 / (G M)^0.5. Radii from R = 0.0282 + 0.935 M (solar units), a straight line through measured red dwarfs.

**Pair model.** Each star fills an equipotential surface of the Roche potential and rotates with the orbit. Brightness of a surface patch: local gravity to the power 0.27, linear limb darkening 0.35. Eclipses: the other star is taken as a sphere of equal volume. Light ratio of the two stars: mass ratio squared. The fit varies tilt, phase and mean level. The fit numbers use the scatter actually left after a sine wave (0.62 percent), which is larger than the scatter of the comparison stars (0.50 percent).

# Limits

- No spectrum. Masses, radii and the distance are estimates from colors.
- The F087 errors are the scatter of the comparison stars per detector (6 to 12 stars).
- The model was not compared with a standard program such as PHOEBE or ellc.
