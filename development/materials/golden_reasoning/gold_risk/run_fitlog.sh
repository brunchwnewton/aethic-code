#!/bin/bash
# run_fitlog.sh <r tag, 00 or 09>: refit the nine cells at one correlation and log what the optimizer reported
cd "$(dirname "$0")"
for c in cells/cell_t*_r$1.json; do b=$(basename $c .json); python3 -I gold_risk_fitlog.py run $c fitlog/fitlog_${b#cell_}.json; done
echo done $1
