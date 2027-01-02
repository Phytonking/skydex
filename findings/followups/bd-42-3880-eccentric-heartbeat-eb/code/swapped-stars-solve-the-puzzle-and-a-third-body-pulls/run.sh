#!/bin/bash
# after fetch.sh; about 8 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in rv drift star geo puls wav ecl oc third sb2;do $PY $x.py > $x.txt 2>/dev/null;done
