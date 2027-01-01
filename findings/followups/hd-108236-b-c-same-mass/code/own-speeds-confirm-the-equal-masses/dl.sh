# public 1D spectra from the ESO archive
cd "$(dirname "$0")"; mkdir -p d/h d/e
(tail -n +2 entry/HARPS.csv | cut -d, -f1 | sed 's/^/h /'; tail -n +2 entry/ESPRESSO.csv | cut -d, -f1 | sed 's/^/e /') | xargs -P 8 -L 1 bash -c '[ -s "d/$0/$1.fits" ] || curl -s -f --retry 3 -o "d/$0/$1.fits" "https://dataportal.eso.org/dataPortal/file/$1"'
echo done
