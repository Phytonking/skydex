---
id: two-ultracool-companions-j1715-lp-557-72
name: "Two dim companions near the star and brown dwarf border: 2MASS J1715+1809 B and LP 557-72 B"
batch_count: 2
short_description: "Gaia DR4 shows a new pair of very cool dwarfs 27 au apart; DESI gives LP 557-72 B its first type, M9"
claim: "Gaia DR4 gives the first parallax for a faint source 0.60 arcsec from the M dwarf 2MASS J17153817+1809458. The distances and motions agree, so the two are a pair, about 27 au apart and 45 pc away. The absolute G of 16.9 suggests a type near L1, and the pair's DESI spectrum leaves no room for a white dwarf. LP 557-72 B, a known companion 1.60 arcsec (104 au) from a red dwarf, has an unpublished DESI DR1 spectrum that matches type M9, give or take one subtype."
claim_type: new discovery
status: candidate
kind: ultracool-companions
uat:
- Brown dwarfs
- Low mass stars
- Binary stars
- Trigonometric parallax
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 258.90870
  dec_deg: 18.16313
identifiers:
- 2MASS J17153817+1809458 B
- Gaia DR4 4548303300550138112
- LP 557-72 B
- Gaia DR4 3712955457380322048
summary_rows:
- label: J1715+1809 B
  value: 0.60 arcsec, 27 au, type near L1
  dim: new companion; type from its brightness only
- label: LP 557-72 B
  value: M9, give or take one subtype
  dim: known companion; first spectral type, from DESI DR1
- label: Distances
  value: 45 and 65 pc
  dim: from the brighter star of each pair, Gaia DR4
reproduce:
  files:
  - path: findings/code/two-ultracool-companions-j1715-lp-557-72/spectra.csv
    label: The numbers in the chart
  - path: findings/code/two-ultracool-companions-j1715-lp-557-72/PROTOCOL.md
    label: Rules of the white dwarf search that turned these up
  - path: findings/code/two-ultracool-companions-j1715-lp-557-72/get_spectra.py
    label: Downloads the DESI spectra
  - path: findings/code/two-ultracool-companions-j1715-lp-557-72/neighbours.py
    label: Lists the brighter star beside each source
  - path: findings/code/two-ultracool-companions-j1715-lp-557-72/find_templates.py
    label: Finds DESI spectra of dwarfs with known types
  - path: findings/code/two-ultracool-companions-j1715-lp-557-72/spectral_types.py
    label: Compares the spectra with those dwarfs
  - path: findings/code/two-ultracool-companions-j1715-lp-557-72/white_dwarf_test.py
    label: Tests for white dwarf light in J1715+1809
  - path: findings/code/two-ultracool-companions-j1715-lp-557-72/chart_data.py
    label: Makes the chart data
  repo: null
  data_inputs: "Gaia DR4, DR3 and DR2; DESI DR1 spectra (SPARCL); UltracoolSheet; UKIDSS LAS DR9, Pan-STARRS1, V/161 (VizieR)"
credit:
  observed_by: "ESA Gaia / DPAC; DESI; UKIDSS"
  measured_by: "Gaia DPAC (distances, motions); DESI (spectra); UltracoolSheet (known types)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. El-Badry et al. 2021 already list LP 557-72 A and B as a pair. Reyle 2018 gave the J1715+1809 system a type of M7.5 from its colours"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and DESI"
known_check:
  date: '2027-01-02'
  sources:
  - "SIMBAD, within 45 arcsec"
  - "El-Badry et al. 2021 pairs, by Gaia number"
  - "UltracoolSheet, the Gaia ultracool companion catalogue, WDS and about 20 lists of nearby and cool stars, by position"
  - "The DR4 ultracool list of J. Gagné (Zenodo 24783628) and C. Roske's DR4 companion list, by position"
  - "GitHub code search and all Skydex files, by Gaia number"
  - "Web search by name"
  - "Not checked: ADS full text"
  result: "No source we checked lists a companion of 2MASS J17153817+1809458. LP 557-72 B is a known companion, in SIMBAD without a spectral type."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-ultracool-companions-j1715-lp-557-72/spectra.csv", "x": "wavelength_angstrom", "y": ["relative_flux"], "by": "star"}
    mode: "scatter"
    x_label: "Wavelength (angstrom)"
    y_label: "Flux, scaled at 8200 angstrom"
    series:
      - label: "LP 557-72 B"
        style: line
        points:
          [[6510, 0.102], [6530, 0.138], [6550, 0.119], [6570, 0.102], [6590, 0.097], [6610, 0.091], [6630, 0.081], [6650, 0.064],
           [6670, 0.065], [6690, 0.049], [6710, 0.063], [6730, 0.04], [6750, 0.063], [6770, 0.07], [6790, 0.077], [6810, 0.084],
           [6830, 0.059], [6850, 0.08], [6870, 0.062], [6890, 0.085], [6910, 0.09], [6930, 0.093], [6950, 0.141], [6970, 0.142],
           [6990, 0.145], [7010, 0.166], [7030, 0.183], [7050, 0.231], [7070, 0.119], [7090, 0.089], [7110, 0.101], [7130, 0.068],
           [7150, 0.07], [7170, 0.09], [7190, 0.113], [7210, 0.111], [7230, 0.115], [7250, 0.199], [7270, 0.222], [7290, 0.227],
           [7310, 0.291], [7330, 0.385], [7350, 0.412], [7370, 0.473], [7390, 0.434], [7410, 0.466], [7430, 0.451], [7450, 0.426],
           [7470, 0.457], [7490, 0.434], [7510, 0.438], [7530, 0.481], [7550, 0.527], [7570, 0.528], [7590, 0.415], [7610, 0.354],
           [7630, 0.283], [7650, 0.242], [7670, 0.126], [7690, 0.193], [7710, 0.124], [7730, 0.255], [7750, 0.264], [7770, 0.262],
           [7790, 0.278], [7810, 0.305], [7830, 0.321], [7850, 0.362], [7870, 0.371], [7890, 0.434], [7910, 0.384], [7930, 0.4],
           [7950, 0.421], [7970, 0.466], [7990, 0.469], [8010, 0.537], [8030, 0.599], [8050, 0.711], [8070, 0.811], [8090, 0.925],
           [8110, 0.93], [8130, 1.071], [8150, 1.061], [8170, 1.075], [8190, 0.721], [8210, 0.895], [8230, 1.071], [8250, 1.095],
           [8270, 1.095], [8290, 0.986], [8310, 0.893], [8330, 0.947], [8350, 0.989], [8370, 0.996], [8390, 0.917], [8410, 0.997],
           [8430, 0.827], [8450, 0.607], [8470, 0.543], [8490, 0.577], [8510, 0.588], [8530, 0.63], [8550, 0.766], [8570, 0.788],
           [8590, 0.818], [8610, 0.876], [8630, 0.776], [8650, 0.811], [8670, 0.923], [8690, 0.854], [8710, 0.782], [8730, 0.839],
           [8750, 0.906], [8770, 1.052], [8790, 1.096], [8810, 1.097], [8830, 1.199], [8850, 1.291], [8870, 0.849], [8890, 1.009],
           [8910, 1.081], [8930, 1.176], [8950, 1.073], [8970, 1.192], [8990, 1.301], [9010, 1.434], [9030, 1.289], [9050, 1.42],
           [9070, 1.317], [9090, 1.506], [9110, 1.577], [9130, 1.662], [9150, 1.608], [9170, 1.694], [9190, 1.764], [9210, 1.738],
           [9230, 1.576], [9250, 1.651], [9270, 1.634], [9290, 1.616], [9310, 1.534], [9330, 1.628], [9350, 1.658], [9370, 1.724],
           [9390, 1.628], [9410, 1.676], [9430, 1.816], [9450, 1.756], [9470, 1.874], [9490, 1.999], [9510, 1.92], [9530, 2],
           [9550, 1.953], [9570, 2.044], [9590, 1.94], [9610, 1.867], [9630, 2.024], [9650, 1.712], [9670, 1.928], [9690, 2.039],
           [9710, 2.05], [9730, 2.053]]
      - label: "2MASSI J1426316+155701 (M9)"
        style: line
        points:
          [[6510, 0.069], [6530, 0.098], [6550, 0.104], [6570, 0.094], [6590, 0.078], [6610, 0.078], [6630, 0.074], [6650, 0.064],
           [6670, 0.065], [6690, 0.061], [6710, 0.068], [6730, 0.061], [6750, 0.067], [6770, 0.078], [6790, 0.07], [6810, 0.075],
           [6830, 0.076], [6850, 0.079], [6870, 0.074], [6890, 0.081], [6910, 0.086], [6930, 0.096], [6950, 0.13], [6970, 0.138],
           [6990, 0.149], [7010, 0.165], [7030, 0.2], [7050, 0.201], [7070, 0.103], [7090, 0.105], [7110, 0.097], [7130, 0.093],
           [7150, 0.089], [7170, 0.094], [7190, 0.121], [7210, 0.114], [7230, 0.142], [7250, 0.182], [7270, 0.213], [7290, 0.249],
           [7310, 0.317], [7330, 0.383], [7350, 0.395], [7370, 0.438], [7390, 0.444], [7410, 0.444], [7430, 0.424], [7450, 0.419],
           [7470, 0.428], [7490, 0.452], [7510, 0.479], [7530, 0.485], [7550, 0.54], [7570, 0.545], [7590, 0.416], [7610, 0.349],
           [7630, 0.281], [7650, 0.182], [7670, 0.091], [7690, 0.132], [7710, 0.116], [7730, 0.244], [7750, 0.258], [7770, 0.272],
           [7790, 0.277], [7810, 0.307], [7830, 0.325], [7850, 0.352], [7870, 0.354], [7890, 0.412], [7910, 0.363], [7930, 0.391],
           [7950, 0.374], [7970, 0.444], [7990, 0.415], [8010, 0.493], [8030, 0.59], [8050, 0.677], [8070, 0.773], [8090, 0.873],
           [8110, 0.927], [8130, 1.042], [8150, 1.059], [8170, 1.113], [8190, 0.7], [8210, 0.905], [8230, 1.08], [8250, 1.115],
           [8270, 1.091], [8290, 0.968], [8310, 0.899], [8330, 0.978], [8350, 0.97], [8370, 1.01], [8390, 0.929], [8410, 1.048],
           [8430, 0.862], [8450, 0.606], [8470, 0.539], [8490, 0.627], [8510, 0.611], [8530, 0.617], [8550, 0.752], [8570, 0.782],
           [8590, 0.835], [8610, 0.851], [8630, 0.768], [8650, 0.811], [8670, 0.861], [8690, 0.811], [8710, 0.741], [8730, 0.797],
           [8750, 0.883], [8770, 1.035], [8790, 1.062], [8810, 1.072], [8830, 1.207], [8850, 1.242], [8870, 0.865], [8890, 1.002],
           [8910, 1.068], [8930, 1.198], [8950, 1.055], [8970, 1.189], [8990, 1.322], [9010, 1.364], [9030, 1.273], [9050, 1.416],
           [9070, 1.276], [9090, 1.468], [9110, 1.554], [9130, 1.649], [9150, 1.59], [9170, 1.72], [9190, 1.765], [9210, 1.732],
           [9230, 1.595], [9250, 1.581], [9270, 1.703], [9290, 1.597], [9310, 1.57], [9330, 1.606], [9350, 1.647], [9370, 1.619],
           [9390, 1.64], [9410, 1.691], [9430, 1.786], [9450, 1.717], [9470, 1.801], [9490, 1.972], [9510, 1.944], [9530, 2.036],
           [9550, 1.961], [9570, 2.046], [9590, 1.92], [9610, 1.821], [9630, 1.999], [9650, 1.752], [9670, 1.973], [9690, 2.001],
           [9710, 2.088], [9730, 2.043]]
      - label: "2MASS J1715+1809, both stars"
        style: line
        points:
          [[6510, 0.115], [6530, 0.155], [6550, 0.155], [6570, 0.151], [6590, 0.109], [6610, 0.11], [6630, 0.093], [6650, 0.081],
           [6670, 0.087], [6690, 0.071], [6710, 0.081], [6730, 0.073], [6750, 0.08], [6770, 0.091], [6790, 0.083], [6810, 0.093],
           [6830, 0.094], [6850, 0.094], [6870, 0.1], [6890, 0.106], [6910, 0.118], [6930, 0.134], [6950, 0.172], [6970, 0.186],
           [6990, 0.205], [7010, 0.225], [7030, 0.267], [7050, 0.245], [7070, 0.132], [7090, 0.116], [7110, 0.121], [7130, 0.101],
           [7150, 0.105], [7170, 0.11], [7190, 0.143], [7210, 0.137], [7230, 0.174], [7250, 0.226], [7270, 0.262], [7290, 0.301],
           [7310, 0.377], [7330, 0.436], [7350, 0.459], [7370, 0.515], [7390, 0.536], [7410, 0.53], [7430, 0.526], [7450, 0.519],
           [7470, 0.543], [7490, 0.564], [7510, 0.605], [7530, 0.61], [7550, 0.673], [7570, 0.67], [7590, 0.525], [7610, 0.481],
           [7630, 0.386], [7650, 0.273], [7670, 0.143], [7690, 0.195], [7710, 0.19], [7730, 0.346], [7750, 0.318], [7770, 0.334],
           [7790, 0.336], [7810, 0.401], [7830, 0.38], [7850, 0.417], [7870, 0.421], [7890, 0.489], [7910, 0.431], [7930, 0.469],
           [7950, 0.454], [7970, 0.518], [7990, 0.501], [8010, 0.58], [8030, 0.663], [8050, 0.744], [8070, 0.824], [8090, 0.909],
           [8110, 0.947], [8130, 1.059], [8150, 1.066], [8170, 1.097], [8190, 0.728], [8210, 0.933], [8230, 1.062], [8250, 1.072],
           [8270, 1.065], [8290, 0.969], [8310, 0.911], [8330, 0.961], [8350, 0.958], [8370, 0.966], [8390, 0.905], [8410, 1.012],
           [8430, 0.831], [8450, 0.625], [8470, 0.581], [8490, 0.649], [8510, 0.632], [8530, 0.64], [8550, 0.754], [8570, 0.765],
           [8590, 0.799], [8610, 0.826], [8630, 0.795], [8650, 0.822], [8670, 0.862], [8690, 0.811], [8710, 0.782], [8730, 0.834],
           [8750, 0.908], [8770, 1.015], [8790, 1.069], [8810, 1.045], [8830, 1.119], [8850, 1.165], [8870, 0.855], [8890, 0.928],
           [8910, 1.051], [8930, 1.083], [8950, 1.027], [8970, 1.119], [8990, 1.183], [9010, 1.214], [9030, 1.156], [9050, 1.249],
           [9070, 1.205], [9090, 1.294], [9110, 1.355], [9130, 1.414], [9150, 1.403], [9170, 1.47], [9190, 1.506], [9210, 1.442],
           [9230, 1.337], [9250, 1.355], [9270, 1.388], [9290, 1.35], [9310, 1.302], [9330, 1.332], [9350, 1.336], [9370, 1.334],
           [9390, 1.344], [9410, 1.393], [9430, 1.433], [9450, 1.41], [9470, 1.464], [9490, 1.515], [9510, 1.521], [9530, 1.556],
           [9550, 1.571], [9570, 1.577], [9590, 1.495], [9610, 1.492], [9630, 1.515], [9650, 1.472], [9670, 1.528], [9690, 1.569],
           [9710, 1.593], [9730, 1.573]]
---

## Plain-language summary
The smallest stars and the largest brown dwarfs look much alike. We report two dim objects near that border, each beside a slightly brighter red dwarf. One was not known to be a companion. The other was known, but nobody we could find had said what type it is. A public sky survey had already taken its spectrum.

## Methods
We were looking at DESI DR1 spectra of sources that Gaia DR4 places among cold white dwarfs by brightness. Some had no Gaia colour and sat within two arcsec of a red dwarf. Two of those turned out to be ultracool dwarfs.

To find spectral types, we compared the spectra with DESI spectra of 152 dwarfs of known optical type, M6.5 to L4.5. When we left each of these out in turn, the method got its type back to within 0.7 subtypes.

## Results
| | 2MASS J1715+1809 A | 2MASS J1715+1809 B | LP 557-72 A | LP 557-72 B |
| --- | --- | --- | --- | --- |
| Gaia DR4 number | 4548303300552572032 | 4548303300550138112 | 3712955457380978816 | 3712955457380322048 |
| G | 17.89 | 20.15 | 17.15 | 20.02 |
| Parallax (mas) | 22.23 ± 0.10 | 22.53 ± 0.38 | 15.43 ± 0.06 | 15.61 ± 0.38 |
| Motion east, north (mas/yr) | -37.1, 94.9 | -41.2, 91.4 | -170.4, -81.5 | -172.2, -82.0 |
| Absolute G | 14.6 | 16.9 | 13.1 | 16.0 |
| Apart | | 0.60 arcsec, 27 au | | 1.60 arcsec, 104 au |

**2MASS J1715+1809 B.** DR3 had this source but gave it no parallax. In DR4 its parallax matches the brighter star within 0.8 times the error. The motions differ by 1.1 km/s, which is slow enough for a bound pair. Between 2016.0 and 2017.5 the two kept their places within about 20 mas, while a fixed background source would have shifted by about 150 mas.

Dwarfs of known type with this absolute G are mostly L0 to L2. A white dwarf could also be this faint, but it would add blue light. The DESI spectrum holds both stars and looks like a plain M7. Against most M7 to M8 dwarfs, we find at most a fifth of the light that a white dwarf of this brightness would add.

**LP 557-72 B.** DESI aimed a fibre at the companion. The best matches are M9, M9 and L0 dwarfs. Its brightness agrees: UKIDSS gives J = 15.74, or absolute J of 11.7, which is usual for L0.

## Limitations
- J1715+1809 B has no spectrum of its own. Its type rests on one magnitude.
- It is close to a star eight times brighter. That can disturb Gaia's measurements, and DR4 gives no fit quality (RUWE) for the brighter star.
- Some light of LP 557-72 A must reach the fibre on B. From the red end of the imaging, we estimate about 15 percent at 9000 angstrom. This makes B look slightly warmer, so L0 is possible.
- We do not know the ages, so we cannot say whether either companion is a star or a brown dwarf.
