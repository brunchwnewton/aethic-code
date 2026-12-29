#!/bin/bash
# run_grid.sh <r>: all truths and sizes at one correlation, 200 replications each
R="$1"; TAG=$(echo "$R" | tr -d .)
for TRUTH in 1 2 3; do for N in 100 300 1000; do
  SEED=$((1391000 + TRUTH * 10000 + N + ${TAG#0} * 7))
  python3 gold_risk_sim.py $TRUTH $N $R 200 $SEED cell_t${TRUTH}_n${N}_r${TAG}.json
done; done
echo done $R
