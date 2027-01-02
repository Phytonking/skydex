# How the checks of a faded target are read (written after the one look, before any single exposure or other epoch was opened)

Objects: C25-62770 (the one faded target). C25-598297 (near miss, never counted) goes through the same checks and is given apart. COS-z13-2 is not repeated.
Measurement: the code of the plan (aperture 0.15 arcsec, same sky ring); in single exposures on the `_cal` frame, position from that frame's own sky
solution, corrected by the shift of catalogue sources on the same detector (at least 5 of them, scatter at most 0.06 arcsec).

1. REAL AT FIRST EPOCH passes if
   a. every single exposure that covers the position in F277W and F444W gives positive flux, and the weighted mean of the exposures of each filter is at least
      4 sigma and within 3 sigma of the mosaic value;
   b. leaving out any one exposure, each filter's mean of the rest stays at least 2.5 sigma;
   c. no pixel within 1.5 pixels of the position is flagged DO_NOT_USE in more than one exposure of a filter; the detector position differs between the dithers by
      more than 5 pixels (jump flags, which leave a pixel usable, are listed but decide nothing);
   d. no movement: the centroids of the exposures of F277W and of F444W (stacked per filter) agree within 0.06 arcsec.
   PERSISTENCE: the same detector pixels are also read in the exposures taken just before on the same detector (up to 2 hours). It fails if a source there reached 50 per cent
   of saturation within 1.5 pixels of the target's detector position in any contributing exposure. A source that stays at the sky position through dithers of more than 5 pixels
   passes in any case, because persistence stays on the detector.
2. LATER IMAGE SOUND: no missing pixel in the aperture, and the neighbours (compact catalogue sources within 40 arcsec, steady value above 50 nJy) have a median F356W over
   steady value between 0.85 and 1.15.
3. NOT MOVED: no source within 2 arcsec in F356W that is absent from the first epoch at more than 5 sigma.
4. OTHER EPOCHS: every public Webb image with a filter between 2.5 and 5 micron that covers the position, and F115W, F150W, F200W. An image after April 2023 that shows
   the source at its 2023 brightness ends the claim. Images too shallow to tell are listed as such.
5. BLIND JUDGING: a fresh reader gets unlabelled pairs (first epoch F277W and F444W, later F356W), same size and same scaling rule: the target, the near miss, 10 steady
   controls of similar brightness and 8 blank places, in random order. The reader says for each pair: source in the first epoch (yes, no, unsure) and source in the later one.
   It passes if the target is called yes and then no, and at most 2 of the 10 controls are called yes and then no.
6. NO SPECTRUM of a steady galaxy there, by position, in the public tables the prior-claim reader finds.

One failure of 1, 2, 4 or 6 ends the claim for that object. A failure of 3 makes it a moving-object candidate. A failure of 5 keeps it out of the claim.
