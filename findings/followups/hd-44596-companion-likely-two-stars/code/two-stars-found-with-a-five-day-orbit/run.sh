#!/bin/bash
# after fetch.sh; about 15 minutes with 9 processes. inner.py = blind search, fine.py = first fit, fast.py = final fit with errors
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY orb.py > orb.txt; $PY inner.py > inner.txt; $PY fine.py > fine.txt; $PY checks.py a > ca.txt; $PY checks.py b > cb.txt
$PY fast.py > fast.txt; $PY mass.py > mass.txt; $PY alt.py > alt.txt; $PY rival.py > rival.txt; $PY visits.py > visits.txt; $PY plant.py > plant.txt
