---
parent: kic-2437595-6d
id: offset-fades-but-odd-and-even-dips-may-differ
title: "KIC 2437595: the lost light is on the star, but odd and even dips may differ"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Kepler's official star images put the lost light 0.3 arcsec east and north of the star, within the errors. The cluster star is out. But odd and even dips differ by 1 to 2 sigma, so a pair of stars at 11.4 days stays possible. Hubble images of 2005 cannot decide."
reproduce:
  command: cd findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/chart.csv
      label: The numbers in the chart
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/tap.py
      label: "Gaia archive query"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/cut.py
      label: "Cuts the Kepler strips"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/run.sh
      label: "Runs every test"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/clock.py
      label: "Period, mid-dip, dip of 2005"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/clock.txt
      label: "Output"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/place.py
      label: "Where the light is lost"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/place.txt
      label: "Output"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/variants.txt
      label: "Output, other settings"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/parity.py
      label: "Odd and even dips"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/parity.txt
      label: "Output"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/dips.csv
      label: "Every dip"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/checks.py
      label: "Half an orbit later, formal errors"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/checks.txt
      label: "Output"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/wrong.py
      label: "No-dip moments"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/wrong.txt
      label: "Output"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/gaia.py
      label: "Gaia signs of a partner"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/gaia.txt
      label: "Output"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/stamps.py
      label: "Hubble: pictures of the stars"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/phot.py
      label: "Hubble: brightness"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/dip.py
      label: "Hubble: comparison stars"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/dip.txt
      label: "Output"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/hubble.py
      label: "Hubble: in the dip and after it"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/hubble.txt
      label: "Output"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/c_target.csv
      label: "Plot: planted on the star"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/c_member.csv
      label: "Plot: planted on the cluster star"
    - path: findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/c_real.csv
      label: "Plot: real dips"
  data_inputs: "Kepler strips of NGC 6791 and official PRF star images (MAST); Hubble ACS programme 10471 (MAST); Gaia DR4 (ESA); light curve of the entry"
evidence:
  - label: "Place of the lost light"
    value: "0.3 arcsec east and north, 1.2 errors each"
  - label: "Cluster star at 2.5 arcsec"
    value: "excluded: fit worse by 110"
  - label: "Odd against even dips"
    value: "differ by 1.1 to 2.3 sigma; 3 to 33% by chance"
  - label: "Half an orbit later"
    value: "nothing (-140 +- 140 ppm)"
  - label: "Hubble during a dip in 2005"
    value: "cannot decide"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/kic-2437595-6d/code/offset-fades-but-odd-and-even-dips-may-differ/chart.csv", "x": "x", "y": ["s1", "s2", "s3"]}
    mode: "scatter"
    x_label: "Arcseconds east of KIC 2437595"
    y_label: "Arcseconds north of KIC 2437595"
    series:
      - label: "Dips planted on the star"
        style: points
        points:
          [[-0.3, 0], [-0.1, 0.1], [0.4, 0], [-0.1, 0], [0, 0.3], [-0.5, 0.1], [-0.3, -0.1], [-0.3, -0.1],
           [0.3, 0.1], [0.3, 0.5], [-0.1, 0.1], [0.5, 0.2], [0.3, 0.1], [0.2, -0.2], [0, -0.2], [-0.2, 0.2],
           [0, -0.4], [-0.2, -0.2], [-0.1, 0], [-0.4, -0.1], [0.7, -0.1], [0.2, -0.3], [-0.4, -0.4], [0.1, 0.4],
           [0.2, 0.4], [0.1, -0.1], [0.4, 0], [0.3, 0], [-0.3, 0.1], [0.3, 0], [0.1, -0.4], [0.2, 0.4],
           [0, -0.1], [-0.3, 0], [0.3, -0.1], [0.1, 0.4], [-0.1, -0.1], [0, -0.1], [-0.1, 0.1], [0.6, 0.4],
           [-0.2, 0.1], [-0.2, -0.1], [-0.4, 0], [0.1, 0.3], [-0.1, 0], [-0.4, 0.1], [0.2, 0], [0.3, -0.1],
           [0.2, -0.2], [0.3, 0.6], [0.2, 0.1], [-0.3, -0.1], [-0.4, -0.2], [-0.2, 0.2], [-0.3, 0.2], [0.1, 0],
           [-0.2, 0.2], [-0.4, 0], [-0.2, -0.2], [-0.1, 0], [-0.2, 0.1], [0, 0], [0.1, -0.5], [0.1, -0.1],
           [0, 0], [-0.1, -0.3], [0.2, -0.1], [0, 0.4], [-0.1, -0.2], [-0.2, 0.1], [-0.2, 0], [-0.5, 0],
           [0.1, -0.5], [-0.3, 0.2], [0, -0.1], [-0.3, 0.1], [-0.2, -0.2], [-0.2, -0.1], [-0.2, -0.2], [-0.2, -0.2],
           [-0.3, 0.1], [0.3, -0.4], [0.3, 0.2], [0, -0.2], [0, 0.3], [0, 0.1], [0.1, 0.3], [-0.1, -0.1],
           [-0.2, -0.1], [-0.1, 0.1], [0.4, -0.3], [0, 0.3], [-0.3, -0.2], [0, 0], [0.3, 0.5], [0.5, 0.1],
           [-0.2, -0.2], [0, 0.2], [0, 0.4], [0.2, -0.5], [-0.1, 0.1], [-0.2, -0.2], [-0.3, 0.1], [-0.1, 0.4],
           [0, -0.2], [0, 0.2], [0, 0], [0.3, -0.2], [-0.5, -0.1], [0.2, 0.1], [-0.4, -0.3], [0.4, -0.2],
           [-0.3, 0.2], [0.1, -0.1], [-0.2, -0.2], [0, 0.1], [-0.2, -0.1], [-0.1, 0], [-0.2, -0.3], [0, -0.2],
           [-0.1, 0.2], [-0.1, 0.1], [-0.1, -0.2], [-0.4, 0.1], [0.1, 0.1], [0, 0.3], [0, 0.1], [0, 0],
           [0.1, -0.4], [-0.5, 0.2], [-0.2, 0], [-0.3, -0.2], [0, -0.4], [-0.1, 0], [0.4, 0], [-0.1, 0],
           [0, -0.2], [-0.1, -0.2], [-0.3, 0.1], [0.1, -0.3], [0, 0], [0.2, 0], [-0.1, -0.1], [-0.2, 0.1],
           [0.2, 0.5], [0, -0.1], [0.1, 0.3], [0.1, -0.2], [-0.3, -0.2], [-0.1, -0.5], [0.1, 0.4], [0, -0.1],
           [0.4, 0.4], [0.6, 0.4], [0.6, 0.1], [0.1, 0.4], [0, -0.1], [-0.2, 0.2], [-0.2, 0.2], [0, 0.1],
           [-0.3, 0.4], [-0.1, 0.3], [0, 0], [0.3, -0.1], [-0.3, 0], [0.2, -0.1], [-0.1, 0], [0, 0],
           [-0.4, -0.1], [-0.1, 0.2], [-0.2, 0.3], [-0.4, 0.1], [-0.2, -0.1], [0.2, -0.1], [0, -0.1], [-0.2, 0.1],
           [-0.2, -0.5], [0.1, 0.2], [0.1, 0.2], [-0.1, 0.2], [0.3, 0], [0.1, 0.1], [0.2, -0.1], [0.2, 0.1],
           [-0.1, 0.1], [0.1, 0], [0.1, 0.3], [0.1, -0.6], [-0.4, 0], [0.1, 0.1], [0, 0.1], [0.2, -0.2],
           [0, 0.1], [0.8, 0.1], [0.1, 0.1], [0.1, 0.1], [-0.2, -0.3], [0.1, 0.5], [0.2, 0], [0, 0.2],
           [-0.5, -0.2], [0.6, -0.4], [0.1, 0.2], [0, 0.1], [0.1, -0.1], [0.1, 0.1], [-0.2, 0], [-0.1, -0.2],
           [-0.1, 0.1], [0.1, 0], [-0.3, -0.1], [0, -0.1], [0.1, -0.8], [0.1, -0.3], [0.1, 0], [0.2, 0.4],
           [-0.4, 0], [-0.2, -0.4], [-0.1, 0], [-0.3, 0.2], [0.5, 0], [-0.3, 0.3], [-0.1, -0.1], [-0.3, 0.2],
           [0.3, 0], [0.1, 0.2], [0.4, -0.5], [0, 0], [-0.2, 0], [-0.2, 0.3], [-0.1, 0.3], [0.1, -0.1],
           [-0.3, 0], [-0.3, -0.2], [-0.4, -0.1], [0.3, 0.1], [0.4, -0.4], [0, 0.1], [0.2, -0.4], [-0.2, 0.4],
           [-0.3, -0.1], [-0.1, -0.6], [0.2, 0], [-0.3, -0.2], [0.1, 0.4], [-0.3, -0.1], [-0.2, -0.1], [-0.6, 0],
           [-0.2, 0.2], [-0.5, 0.1], [0.2, 0.2], [0.6, 0.3], [0, -0.2], [-0.1, 0.1], [-0.2, 0], [0.3, -0.1],
           [-0.1, 0.3], [-0.1, -0.1], [0.1, -0.4], [-0.1, -0.3], [-0.3, -0.2], [-0.1, 0.1], [-0.2, -0.2], [-0.1, 0.3],
           [0.2, 0.2], [0.4, -0.2], [0.1, -0.2], [-0.3, -0.2], [-0.2, 0.2], [0.2, 0.6], [-0.1, 0.3], [-0.4, 0.6],
           [0, -0.1], [-0.2, -0.1], [0, 0.2], [0.4, 0.1], [0, -0.3], [0, -0.5], [-0.2, 0.3], [0, 0.3],
           [0.3, 0.5], [0.3, 0.1], [-0.1, 0], [-0.1, 0.3], [0.5, 0.3], [0.2, 0.2], [-0.1, 0], [-0.1, 0.1],
           [0, -0.8], [-0.1, 0.1], [-0.1, -0.2], [0.1, 0], [0, -0.2], [-0.1, -0.3], [0.3, 0.3], [-0.3, 0.1],
           [0.2, 0.3], [0, 0.1], [0.2, 0.2], [-0.4, 0.3], [0, 0.2], [-0.5, 0.2], [-0.3, -0.1], [-0.1, 0.1],
           [0.1, 0.1], [0.3, -0.2], [-0.1, -0.3], [0.1, 0], [0.2, -0.3], [0.2, 0.1], [0.1, 0.4], [-0.1, 0.5],
           [0.1, 0], [0.3, -0.2], [0, 0.3], [0.2, 0.4], [-0.3, 0.1], [0.2, 0.1], [0.1, -0.5], [-0.1, 0.1],
           [-0.1, 0.2], [0.2, -0.5], [-0.1, -0.5], [-0.2, -0.1], [0.2, -0.4], [-0.1, -0.3], [-0.4, 0.3], [0.1, 0],
           [0, 0], [0.4, 0.1], [0.3, 0.3], [-0.2, -0.4], [0.2, 0.1], [-0.4, 0.2], [0.5, -0.1], [0.1, -0.1],
           [0.4, 0.1], [0, 0.2], [0.2, 0], [0, 0.1], [-0.3, -0.3], [0, 0.2], [0.3, -0.4], [-0.3, -0.1],
           [0, 0.4], [0.4, -0.2], [0.1, -0.1], [0.4, -0.1], [0.5, -0.1], [0, 0.1], [-0.1, -0.1], [-0.3, -0.1],
           [-0.5, 0.1], [0, -0.1], [-0.1, -0.1], [0.6, 0.3], [0.1, 0], [0, 0.3], [0.1, 0], [-0.4, 0.3],
           [0, -0.1], [0, 0.1], [-0.1, -0.1], [0.2, 0.2], [0, 0.2], [-0.5, -0.1], [-0.2, 0], [-0.1, -0.1],
           [0, -0.1], [0, -0.1], [-0.1, -0.2], [0, 0.4], [0.1, 0.2], [0.3, 0.2], [-0.4, 0], [-0.4, -0.2],
           [0.3, 0.1], [0.4, 0.1], [-0.3, -0.4], [0, -0.4], [-0.3, -0.1], [0, -0.2], [0.5, 0.1], [-0.1, -0.1],
           [-0.1, 0], [-0.1, -0.1], [0.4, -0.3], [-0.3, -0.1], [0.2, 0.1], [-0.5, -0.2], [0, -0.2], [0.6, 0],
           [0, 0.1], [0.2, 0.2], [0.1, -0.7], [0, -0.2], [-0.4, -0.1], [0.6, 0.1], [-0.2, -0.2], [0.1, 0]]
      - label: "Dips planted on the cluster star"
        style: points
        points:
          [[2.2, -1.3], [2.2, -1.3], [2.6, -1.1], [2.4, -1.1], [1.7, -1.6], [2.2, -1.2], [2.6, -1], [2.3, -1.1],
           [1.8, -1.3], [2, -1.2], [2.1, -1], [2.1, -1.2], [2, -1.1], [2.2, -1.1], [2.1, -1.4], [2.5, -1],
           [1.9, -1.5], [2.1, -1.3], [2, -1.4], [2.2, -1.2], [2.2, -1], [2.5, -1], [2.3, -0.9], [2.1, -1.1],
           [1.8, -1.4], [2.4, -0.9], [1.6, -1.8], [2.3, -1.3], [2.1, -1.3], [2.3, -1.4], [2.4, -1.3], [1.9, -1.5],
           [2.5, -1.3], [2.3, -1.4], [1.9, -1.2], [2.6, -1.2], [2.4, -1.1], [2.6, -1.1], [2.2, -0.9], [2.4, -1.2],
           [2.3, -1.4], [2.3, -1.1], [2.5, -1], [2, -1.1], [2.5, -0.9], [2.3, -1.1], [2.1, -1.1], [2.2, -1.3],
           [2.1, -1.3], [2.2, -1.6], [2.3, -1.3], [2.6, -1.3], [2.5, -0.9], [1.9, -1.3], [2.1, -1], [2.3, -1.3],
           [2.3, -1.2], [2.3, -0.9], [2.2, -1], [2.4, -1], [2.2, -1.2], [2.3, -1.1], [2.1, -1.3], [2, -1.1],
           [2.2, -1.6], [2.3, -1.1], [2, -1], [2.1, -1], [2.1, -1.4], [2.1, -1.2], [2.3, -1], [2.5, -1],
           [2.1, -1.1], [2.2, -1.1], [2.2, -1.3], [2.4, -1.4], [2, -1.4], [2.5, -1.1], [2.3, -1.2], [2.3, -1.1],
           [2.2, -1.2], [2.3, -1.3], [2.3, -0.9], [2.2, -1.2], [2.3, -1.2], [2.3, -1.3], [2.2, -1.4], [2.2, -1.3],
           [2.5, -1.1], [2.3, -1.2], [2, -1.3], [2.2, -0.8], [2.5, -1.2], [2.2, -1.2], [2.2, -1.1], [2, -1.4],
           [1.8, -1.2], [2.3, -1.3], [2.3, -1.1], [2.2, -1.2], [2.3, -1.2], [2.3, -1.2], [2.3, -1.3], [2, -1.3],
           [2, -1.4], [2.4, -1.1], [2.1, -1.3], [1.9, -1.3], [2.4, -0.9], [2.1, -1.1], [2.2, -1.2], [2.1, -1.6],
           [2.2, -1.3], [2.2, -1.2], [2.6, -1.2], [2.2, -1.1], [2.3, -1], [2.3, -1.3], [2.5, -1], [2, -1.5],
           [2.3, -1.4], [2.1, -0.8], [1.9, -1.4], [2.3, -1.3], [2.3, -1.1], [2.2, -1.1], [2.2, -1], [2.5, -0.8],
           [2.5, -1.2], [2.4, -1.1], [2.5, -0.9], [2.5, -1.2], [2.3, -1.1], [2.5, -1.1], [2.2, -0.9], [2.1, -1.1],
           [2.4, -1.4], [2.4, -1.2], [2.2, -1.3], [2.5, -1.2], [2.2, -1.4], [2.4, -1], [2.3, -1.1], [2.1, -1.3],
           [2.2, -1], [2.3, -1.1], [2, -1.5], [2.5, -1.2], [2.4, -1.1], [2.4, -1.3], [2.3, -1.2], [2.4, -1.3],
           [2.2, -0.8], [2.4, -1.2], [2.2, -1.2], [2.3, -1], [2.4, -1.2], [1.8, -1.1], [1.8, -1.3], [2.6, -1.1],
           [2.1, -1.1], [2, -1.3], [2, -1.3], [2.3, -1], [1.8, -1.3], [2.2, -1], [2.3, -0.9], [2.3, -1.2],
           [2.5, -1], [2.2, -1.4], [2.5, -1.1], [1.9, -1.4], [2.3, -1], [2, -1.1], [2.3, -1.3], [2.4, -0.9],
           [2.3, -1.1], [2.6, -1], [2.3, -1.3], [2.3, -1.3], [2.2, -1], [2, -1.2], [2.2, -1.4], [2.1, -1.2],
           [2, -1.2], [2.4, -0.8], [2.1, -1.5], [2.1, -1.2], [2.2, -1], [2.3, -1.3], [1.9, -1.1], [2.3, -1],
           [2.3, -1.3], [1.9, -1.3], [2.5, -1], [2.1, -0.8], [2.2, -1.1], [2.3, -1], [2, -1.5], [1.8, -1.4],
           [2.5, -1.5], [2.3, -1.1], [2.1, -1.3], [2.2, -1], [2.7, -1.1], [1.9, -1.8], [2, -1.2], [2.3, -1.1],
           [2.3, -1.3], [2.3, -0.9], [2, -1.1], [2.1, -1.1], [2, -1.3], [2.3, -1.2], [2.4, -1.4], [2.5, -0.9],
           [2.2, -1.1], [2, -1.1], [2.6, -1], [2.5, -0.8], [2.3, -1], [2.2, -1.3], [2.2, -1.4], [2.1, -1.1],
           [2.5, -1.2], [2, -1], [2.1, -1.1], [2.2, -1], [1.9, -1.2], [2.2, -0.9], [2.4, -1.1], [2.2, -1.3],
           [2.1, -1.2], [1.9, -1.4], [1.9, -1.5], [2.2, -1.1], [2.5, -1], [2.3, -1], [2.2, -1.2], [2.3, -0.9],
           [2.1, -1.3], [2.1, -1.1], [2.1, -1], [2.4, -1.1], [2.1, -0.9], [2.3, -1.1], [2.5, -0.8], [2.2, -1.2],
           [2.1, -1.4], [2.2, -1.2], [2.1, -1.2], [2.1, -1.2], [2.3, -0.9], [2.1, -1], [1.8, -1.4], [2.4, -1.1],
           [2.2, -1.1], [1.9, -1.1], [1.9, -1.3], [2, -1.1], [2.1, -1.2], [2.3, -1.1], [2.3, -1.1], [2.2, -1.2],
           [2.1, -1.1], [2.3, -1.4], [2.3, -1.1], [2.1, -1.3], [2.4, -1.3], [2.1, -0.9], [2.1, -1.3], [2.4, -1.1],
           [2.3, -1], [1.9, -1.3], [2, -1.4], [2.4, -1.2], [2.2, -1.4], [2.1, -1.1], [2.1, -1], [2.3, -1],
           [1.7, -1.4], [2.4, -1.3], [2.3, -1.2], [2.3, -1.2], [2.1, -1], [2.2, -1.1], [2.2, -1.3], [2.2, -1.3],
           [2.4, -1.4], [2.1, -1.4], [2.4, -1.1], [2.5, -1], [2, -1.2], [1.9, -1.3], [2.6, -1], [2.2, -1.2],
           [2.1, -1.3], [2.2, -1.2], [2.2, -1.1], [2.5, -1.2], [2.4, -1], [1.9, -1.5], [2.3, -1.2], [2.4, -1.2],
           [2.3, -1.1], [2.1, -1.1], [2, -1.2], [2, -1.4], [2.3, -1], [2.6, -1.2], [2.2, -1.4], [2.2, -1.1],
           [2.5, -1], [2, -1.2], [2, -1.2], [2.3, -1], [2.6, -1.2], [1.8, -1.3], [2.1, -1.3], [1.8, -1.6],
           [1.8, -1.3], [2, -1.1], [2.1, -1.4], [2.4, -0.9], [2.2, -1.3], [1.9, -0.8], [2.7, -1.2], [2.2, -1.5],
           [2.1, -1.3], [2.2, -1], [1.9, -1.3], [2.4, -1.1], [2.1, -1.2], [2, -1.3], [2.5, -1], [2.1, -1.4],
           [2.2, -1.3], [1.8, -1.4], [2.1, -1.2], [2.1, -0.8], [2.2, -1.1], [2.2, -1.3], [2.4, -1.4], [2, -1.2],
           [2.3, -1.1], [2.1, -1.2], [2.2, -1.4], [2.3, -1], [2.2, -1.3], [2.4, -1], [2.1, -1.2], [2.4, -1],
           [2.4, -1.3], [2.2, -1.4], [2.6, -1.1], [2, -1.1], [2.3, -1.2], [2.3, -1.2], [1.9, -1], [2.3, -1.2],
           [2.4, -1.5], [2.3, -1], [1.9, -1.5], [2.1, -1.3], [2.3, -1], [2, -1.1], [2.4, -1.1], [2.1, -1.3],
           [2.4, -0.9], [2.1, -1.2], [2.1, -1.1], [1.9, -1.6], [2, -1.4], [2.1, -1], [2.3, -1.1], [2.3, -1.2],
           [2.2, -1.3], [2, -1.1], [2.2, -1.2], [2.4, -1], [2, -1.4], [2.2, -1.3], [2.1, -1.5], [2, -1.2],
           [2.3, -0.9], [2.2, -1.4], [2.4, -1.2], [2, -1.2], [2.6, -0.9], [2.3, -1.2], [2.1, -1.1], [2.1, -1.1],
           [2.4, -1.2], [2.4, -1.3], [1.9, -1.2], [2.4, -1.3], [1.9, -1.7], [2.8, -0.9], [2.4, -1.1], [2.3, -1.2]]
      - label: "Real dips"
        style: points
        points:
          [[0.3, 0.3]]
---

## Findings

**The dips are real and they belong to KIC 2437595, not to the cluster star beside it. The entry's main worry, lost light half an arcsecond off the star, fades: with Kepler's official star images the place agrees with the star. But we add a new doubt. Every second dip looks a little shallower. This is only a hint of 1 to 2 sigma. If it is real, the cause is a pair of stars that circle each other in 11.4 days, and not a planet.**

| | Entry | This check |
|---|---|---|
| Period (days) | 5.71165 ± 0.00005 | 5.71164 ± 0.00005 |
| Mid-dip (BJD_TDB) | 2455735.520 ± 0.004 | 2455735.520 ± 0.004 |
| Average loss in the dip (ppm) | 1470 ± 150 | 1765 ± 140 |
| Half an orbit later (ppm) | −70 ± 150 | −140 ± 140 |
| Cluster star at 2.5 arcsec, fit worse by | 86 | 110 |
| Place of the lost light | 0.4 to 0.6 arcsec off, 1.6 to 3.2 errors | 0.3 east, 0.3 north, 1.2 errors each |

We went back to the raw Kepler strips. Our program is new, and it uses the star images that NASA measured for each detector. The entry had built its star images from the cluster stars. The Kepler data are the same. The period comes from the entry's own light curve.

Our dip is a fifth deeper. That would make the planet about a tenth larger, or 5.3 Earth radii, which is inside the entry's range of 4.0 to 6.0.

### Where the light is lost

We planted dips exactly on the star, in the real noise, and asked the same program where they are.

| Dips | Place (arcsec) |
|---|---|
| Real | 0.3 east, 0.3 north |
| Planted on KIC 2437595 | 0.0 ± 0.25 east, 0.0 ± 0.24 north |
| Planted on the cluster star | 2.2 ± 0.2 east, 1.2 ± 0.2 south |

A free place fits better than the star by 2.3. For dips planted on the star the middle value is also 2.3. So the offset is what noise makes. In five other versions of the test the place moves between 0.2 and 0.5 east and 0.2 and 0.4 north. In the version with the widest window, 22% of planted dips gain as much.

The cluster star is out. Dips planted on it prefer it by 157 to 326. The real dips prefer KIC 2437595 by 110.

### Odd and even dips

A planet makes all dips equally deep. Two stars of slightly different brightness do not. We measured each dip and shuffled the labels "odd" and "even" inside each quarter.

| Data | One half of the dips (ppm) | Other half (ppm) | Difference | By chance |
|---|---|---|---|---|
| Our pixels, main setting | 1990 | 1530 | 1.7 sigma | 10% |
| Narrower window | 2040 | 1470 | 2.3 sigma | 3% |
| Wider window | 1960 | 1650 | 1.1 sigma | 33% |
| Only the middle of the dip | 2130 | 1770 | 1.3 sigma | 20% |
| The entry's light curve | 1790 | 1330 | 1.8 sigma | 8% |

The sign is the same in both halves of the mission and at all four places on the detector. The entry also lists the two depths, 1660 and 1290 ppm, but does not discuss them. None of this proves a difference. It shows that equal dips are not proven either.

## Controls

- **No dip.** At other moments of the orbit the same sum gives −12 ± 139 ppm. The largest of 3,000 draws is 478 ppm.
- **Gaia.** The star shows no sign of a close partner. All four Gaia quality numbers are normal for 1,196 stars of this brightness. A faint or very close partner would not show.
- **Planted dips** on both stars come back at the right place.

## Tests that did not settle anything

Hubble happened to watch this field during a dip. Programme 10471 took six long exposures on 13 July 2005, and the entry does not mention them. Our clock puts the middle of a dip inside that visit, to within half an hour. The first four exposures lie in the dip, and the last two after it. The fourth has only a 63% chance to be fully inside. Hubble shows both stars apart.

| Star | Expected brightening after the dip | Measured |
|---|---|---|
| KIC 2437595, if it has the dip | 0.15 to 0.18% | 0.44 ± 0.26% |
| Cluster star, if it has the dip | 0.4 to 0.5% | 0.06 ± 0.19% |

Both numbers lean towards KIC 2437595, but both stars are overexposed, and single exposures scatter by 0.2%. The result for the cluster star depends on one odd exposure. Without it the number is 0.34 ± 0.22%. So Hubble does not decide.

## Limits

- Same Kepler images as the entry. Only the Hubble exposures are new data.
- A star closer than about 0.6 arcsec cannot be told apart from the target in Kepler. Then only the entry's Hubble limits help.
- The first look at odd and even dips gave 3 sigma, because we used errors that were too small. The table has the corrected ones. We looked at this only after the other tests, and four settings were tried.
- We also tried to model the star images in the Hubble exposures. Too few stars were unsaturated, the model was poor, and we dropped it.
- We did not repeat the entry's odds calculation. Its 3% does not include a real difference between odd and even dips.

## Next steps

- A short exposure series from a 2 to 4 metre telescope over two dips in a row would test whether they are equally deep. The dips are 0.15% to 0.2% deep, and the star has magnitude 17.8, so this is hard.
- A few speed measurements would show a pair of stars at once: two stars in 11.4 days swing by tens of kilometres per second.
- Hubble programme 17402 took exposures of this field in February 2025. The visits that we found covering the star end about 4.6 hours before the middle of a dip (give or take an hour), so they do not help.
