#!/bin/bash
# K2 pixel files of campaign 10 (early part c101, main part c102) from MAST: the target and the nearest stars in near.txt
mkdir -p d/tpf
get(){ n=$1;c=$2;f=d/tpf/${n}_$c.fits.gz; [ -s $f ] || curl -sf --retry 3 "https://archive.stsci.edu/missions/k2/target_pixel_files/c$c/${n:0:4}00000/${n:4:2}000/ktwo${n}-c${c}_lpd-targ.fits.gz" -o $f; }
export -f get
(echo 201115061; head -${1:-70} near.txt | cut -d' ' -f1) | sort -u | while read n; do echo $n 101; echo $n 102; done | xargs -P 6 -L1 bash -c 'get $0 $1'
ls d/tpf/*_101* | wc -l; ls d/tpf/*_102* | wc -l
