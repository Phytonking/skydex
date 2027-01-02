#!/bin/bash
# after fetch.sh; about 2 minutes with 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in spec orbit third dips fit missing;do $PY $x.py > $x.txt 2>/dev/null;done;$PY chart.py
