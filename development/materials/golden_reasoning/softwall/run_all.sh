#!/bin/bash
# run_all.sh (R1394): the runs behind the table of softwall_gold.tex, with their seeds. Two streams for two cores.
# Build first: gcc -O3 -march=native -o softwall_mc softwall_mc.c -lm
B=${1:-./softwall_mc}
( $B 0 1 1000000 139401 0.02 > run_0_1.txt;  $B 0 3 200000 139406 0.01 > run_0_3_halfstep.txt ) &
( $B 0 3 200000 139405 0.02 > run_0_3.txt;   $B 1 1 200000 139404 0.02 > run_1_1.txt; $B 0 0 200000 139402 0.02 > run_0_0.txt;
  $B -1 1 200000 139403 0.02 > run_-1_1.txt; $B 0 1 200000 139407 0.01 > run_0_1_halfstep.txt ) &
wait
