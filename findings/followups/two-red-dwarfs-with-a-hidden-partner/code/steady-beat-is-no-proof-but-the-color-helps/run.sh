#!/bin/bash
# after fetch.sh; about a minute. pool.csv is Gaia DR3 (vari_short_timescale with gaia_source), class.csv is Gaia DR4 (vari_classifier_result)
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in pick light years steady colour exposures chart;do $PY $x.py > $x.txt 2>/dev/null;done
