#!/bin/bash
# after fetch.sh; about 3 minutes with 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in seas cmp old wave orbit null ahead long extra ctl;do $PY $x.py > $x.txt;done;$PY chart.py
