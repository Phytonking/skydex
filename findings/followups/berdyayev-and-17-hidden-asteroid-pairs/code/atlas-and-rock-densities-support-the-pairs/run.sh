#!/bin/bash
# after fetch.sh; about 6 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY atlas.py > atlas.txt; $PY spin.py > spin.txt; $PY pair.py > pair.txt; $PY pair.py ctl > ctl.txt; $PY plant.py > plant.txt; $PY table.py
