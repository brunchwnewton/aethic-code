#!/bin/bash
set -eu
for pass in 1 2 3 4; do
  for paper in active_space active_space_companion; do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error "$paper.tex"
    if [ "$pass" = 1 ]; then bibtex "$paper"; fi
  done
done
