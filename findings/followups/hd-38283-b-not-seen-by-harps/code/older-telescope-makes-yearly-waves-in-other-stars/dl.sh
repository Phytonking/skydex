# 71 public HARPS spectra of HD 38283 (ESO archive)
cd "$(dirname "$0")"; mkdir -p d/h
grep ',HARPS,' entry/eso.csv | cut -d, -f1 | xargs -P 8 -I{} bash -c '[ -s "d/h/$0.fits" ] || curl -s -f --retry 3 -o "d/h/$0.fits" "https://dataportal.eso.org/dataPortal/file/$0"' {}
echo done
