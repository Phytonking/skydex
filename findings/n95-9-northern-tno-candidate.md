---
id: n95-9-northern-tno-candidate
name: Northern-sky potential dwarf planet candidate n95_9
short_description: "A possible distant icy world found in northern-sky archival images"
claim: "Archival observations are consistent with an unconfirmed trans-Neptunian object that may be large enough to be a dwarf planet."
claim_type: new discovery
kind: trans-Neptunian object
uat: ["Trans-Neptunian objects", "Dwarf planets"]
moving: true
discoverer: "Emmett Bicker (@emmett-bicker)"
discovered_date: "2027-01-02"
viewer: figure
images: {cutout: "findings/assets/n95-9-northern-tno-candidate/cfht_3x3_blink.png", cutout_label: "CFHT MegaCam archival 3x3 blink matrix", crosshair: false, figure: "findings/assets/n95-9-northern-tno-candidate/slide_3_orbit.png", figure_caption: "Top-down schematic of the fitted orbit. This object remains an unconfirmed candidate."}
coords: {ra_deg: 157.4901, dec_deg: 41.2747, epoch_mjd: 61407}
identifiers: ["n95_9 (internal pipeline ID)"]
reproduce: {data_inputs: "https://doi.org/10.5281/zenodo.25905558"}
credit: {observed_by: "Pan-STARRS1, Bok 2.3 m, KPNO Mayall 4 m, CFHT MegaCam", measured_by: "Emmett Bicker with GPT-6.3 Astra", found_by: "Emmett Bicker with GPT-6.3 Astra"}
data: {survey: "Pan-STARRS1, BASS, MzLS, and CFHT MegaCam", release: "Archival observations, 2010-2020", usage: "Public archives; release CC BY 4.0"}
known_check: {date: "2027-01-02", sources: ["https://doi.org/10.5281/zenodo.25905558"], result: "The release reports no matches in MPCORB, MPC ITF, SkyBoT, public Skydex outer-Solar-System lists, or 2026 discovery preprints. Private or unreleased submissions cannot be excluded."}
reported_to: "MPC designation not assigned; submission status not stated"
---

## Plain-language summary
Using 6.3 Astra, I found a potential dwarf planet hiding in public telescope data. The candidate appears in northern-sky archival images, but it is not yet independently confirmed or formally designated.

## Introduction
Many icy bodies orbit beyond Neptune, while only a subset may be large enough to be dwarf planets. This candidate, internally labeled n95_9, is described in the public Zenodo release dated 2 January 2027; that date is the release date, not a verified discovery date.

## Methods
The release combines archival astrometry from Pan-STARRS1, Bok/BASS, Mayall/MzLS and CFHT MegaCam and fits a barycentric orbit. It reports a Pan-STARRS1 shift-and-stack detection against 160 off-track null trials and a blind prediction of the third CFHT night; May 2020 exposures near a satellite streak were excluded from the orbit fit. Astrometry, covariance, cutouts, verification figures and a reproduction script are available in the linked release.

## Results
The release reports a fitted semimajor axis of 46.965 +/- 0.010 AU, eccentricity 0.2307 +/- 0.0003 and inclination 31.002 degrees, with a distance of approximately 55.84 AU on 2 January 2027. Its H_V of 4.95 implies a nominal diameter near 450 km for albedo 0.09; the reported range is 305-680 km for albedos 0.20-0.04. These are model-dependent estimates, not a measured size or proof of dwarf-planet status.

## Discussion
The release reports no public catalog matches in checks made on 2 January 2027, but private or unreleased submissions cannot be ruled out. Independent recovery and orbit verification, followed by Minor Planet Center adjudication, are needed. A 2027 recovery ephemeris is included in the release.
