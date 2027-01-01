#!/bin/bash
# about 4 minutes on 9 cores; needs numpy, scipy, astropy
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY prep.py > prep.txt && $PY psf.py > psf.txt && $PY pcs.py > pcs.txt && $PY two.py > two.txt && $PY variants.py > /dev/null && $PY plant.py > plant.txt && $PY plantf.py > plantf.txt
$PY geo.py > /dev/null && $PY fits.py > /dev/null && $PY -W ignore checks.py > checks.txt && $PY -W ignore swap.py > swap.txt && $PY -W ignore curve.py > curve.txt
