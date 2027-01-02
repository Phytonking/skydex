#!/bin/bash
# after fetch.sh; about 4 minutes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in lc times spot small checks speeds beat size rv chance behind;do $PY $x.py > $x.txt 2>/dev/null;done
