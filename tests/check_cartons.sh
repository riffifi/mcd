#!/bin/bash
set -euo pipefail
mkdir -p .ui/tests
javac -encoding UTF-8 -d .ui/tests src/ru/local/mcd/CartonPatterns.java tests/CheckCarton.java
python3 tests/carton_cases.py | java -cp .ui/tests CheckCarton |
 awk 'BEGIN {split("0 0 0 1 2 2 2 3 4 5 6 10 12 12 11 8 7 7 13 9", expected)}
 ($1<20 && $2!=expected[$1+1])||($1>=20 && $2>=0){print;err++}END{print NR,"checks",err+0,"mismatches";exit (err!=0 || NR!=140)}'
