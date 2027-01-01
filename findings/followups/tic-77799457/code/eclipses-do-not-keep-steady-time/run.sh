#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 6 minutes
export OPENBLAS_NUM_THREADS=1
python3 lc.py c > lc.txt; python3 clock.py > clock.txt; python3 times.py > times.txt
for w in 0 2; do # masks of 1x1 and 5x5 pixels
  mkdir -p ap$w; sed "s/<=1)&(np.abs(yy-round(float(y0)))<=1/<=$w)\&(np.abs(yy-round(float(y0)))<=$w/;s#'d/lc_#'d/lc${w}_#;s#f'd/lc_#f'd/lc${w}_#" lc.py > ap$w/lc.py; sed "s#d/lc_c#d/lc${w}_c#" times.py > ap$w/times.py
  python3 ap$w/lc.py c > /dev/null; python3 ap$w/times.py > times_ap$w.txt
done
python3 ap.py > ap.txt; python3 phot.py > phot.txt; python3 pboot.py > pboot.txt; python3 ctl.py > ctl.txt; python3 drift.py > drift.txt; python3 ltt.py > ltt.txt; python3 mass.py > mass.txt; python3 plot.py
