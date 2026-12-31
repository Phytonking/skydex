#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 5 minutes
export OPENBLAS_NUM_THREADS=1
python3 dips.py > dips.txt; python3 srch.py > srch.txt; python3 stat.py > stat.txt; python3 ev.py > ev.txt; python3 orb.py > orb.txt
python3 chk.py > chk.txt; python3 more.py > more.txt; python3 where.py > where.txt; python3 vary.py > vary.txt; python3 plot.py
python3 sense.py > sense.txt
