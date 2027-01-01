#!/bin/bash
# after fetch.sh; a few minutes with 9 processes
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
for s in numax dnu high dyn mass orun joint final; do $PY -W ignore $s.py > $s.txt; done
