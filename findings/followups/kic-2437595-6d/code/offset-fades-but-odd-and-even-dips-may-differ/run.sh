#!/bin/bash
# after fetch.sh
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
for s in clock place parity checks wrong gaia; do $PY -W ignore $s.py > $s.txt; done
for v in "0.15 4.3 .065" "0.3 4.3 .065" "0 3.3 .065" "0 5.3 .065" "0 4.3 .05"; do $PY place.py $v; done > variants.txt
$PY stamps.py > /dev/null; $PY phot.py; $PY hubble.py > hubble.txt; $PY dip.py > dip.txt
