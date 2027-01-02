#!/bin/bash
# after fetch.sh; draw.py and size.py take several minutes each
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in lcs depth clock rv nbl gaia long size draw lines;do $PY $x.py > $x.txt 2>/dev/null;done
