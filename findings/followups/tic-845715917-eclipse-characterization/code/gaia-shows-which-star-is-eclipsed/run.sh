#!/bin/bash
# after fetch.sh; under a minute
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in tess fitt events gaia control flags group;do $PY $x.py > $x.txt 2>/dev/null;done;$PY chart.py
