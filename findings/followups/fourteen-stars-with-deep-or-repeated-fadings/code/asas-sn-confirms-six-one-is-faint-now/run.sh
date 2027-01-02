#!/bin/bash
# after fetch.sh; about 1 minute
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in ev curve slope now events;do $PY $x.py > $x.txt;done
