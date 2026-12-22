#!/bin/bash
set -eu
export PYTHONPATH=".deps:${PYTHONPATH:-}"
mkdir -p inspection
python3 auditart.py
sed "s/latest-mcd-rus/work/g;s@'sheet.jpg'@'inspection/final-rasters.jpg'@;s@'names'@'inspection/raster-index'@" sheet.py |python3
PYTHONPATH=.deps python3 navcheck.py
python3 extras.py
python3 animation-sheet.py
python3 check-raster.py
python3 services-review.py
python3 details-review.py
