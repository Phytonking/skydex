#!/bin/bash
# after fetch.sh; about 6 minutes with 9 processes. tri.py = model, final.py = fit with template stars, free.py = test with a free spectrum for the pair
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY rv2.py > rv2.txt; $PY third.py > third.txt; for m in fit scan boot plant; do $PY final.py $m > f_$m.txt; done
$PY free.py > free.txt; $PY next.py > next.txt; $PY mass.py > mass.txt; $PY visits.py > visits.txt
