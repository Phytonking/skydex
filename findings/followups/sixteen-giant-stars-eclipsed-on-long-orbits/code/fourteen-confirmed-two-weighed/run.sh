#!/bin/bash
# after fetch.sh; about 6 minutes with 8 processes. The order matters: later scripts read files written by earlier ones
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in fold refine other table odd two swing mc2 share twin miss posi2 chart;do $PY $x.py > $x.txt 2>/dev/null;done
