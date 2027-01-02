#!/bin/bash
# after fetch.sh; about 2 minutes with 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY lc.py;$PY wasp.py > wasp.txt;$PY mod.py > mod.txt;$PY depth.py > depth.txt;$PY gaia.py > gaia.txt;$PY chart.py
