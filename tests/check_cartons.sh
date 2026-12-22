#!/bin/bash
set -euo pipefail
mkdir -p .ui/tests
javac -encoding UTF-8 -d .ui/tests src/ru/local/mcd/CartonPatterns.java tests/CheckCarton.java
python3 tests/carton_cases.py | java -cp .ui/tests CheckCarton |
 awk '($1<20 && $2<0)||($1>=20 && $2>=0){print;err++}END{print NR,"checks",err+0,"mismatches";exit (err!=0 || NR!=140)}'
