#!/bin/bash
# after fetch.sh; about 8 minutes with 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in lc2 aql duo alone posi mc;do $PY $x.py > $x.txt;done;$PY chart.py
