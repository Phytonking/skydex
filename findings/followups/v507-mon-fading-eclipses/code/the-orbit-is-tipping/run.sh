#!/bin/bash
# after fetch.sh; about 2 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY psf.py > psf.txt;$PY lc.py > lc.txt;$PY tilt.py > tilt.txt;$PY more.py > more.txt;$PY seasons.py > seasons.txt;$PY sims.py > sims.txt
