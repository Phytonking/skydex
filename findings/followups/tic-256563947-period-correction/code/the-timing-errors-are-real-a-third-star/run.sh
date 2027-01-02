#!/bin/bash
# after fetch.sh; rand.py takes about 10 minutes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in ecl alone when one more rv nbl lcs lines;do $PY $x.py > $x.txt 2>/dev/null;done
$PY rand.py 0 90 > rand.txt
