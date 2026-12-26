#!/bin/sh
# Run from the directory containing the eleven .tex files.
set -eu
compile () {
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error "$1.tex" > "$1.console" || { tail -45 "$1.console"; exit 1; }
}
compile active_short
for p in active_i active_ii active_iii active_iv active_network active_event active_vertex active_count active_held active_paradox; do
  compile "$p"
  bibtex "$p" > "$p.biblog" || { cat "$p.biblog"; exit 1; }
done
for pass in 1 2 3; do
  for p in active_i active_ii active_iii active_iv active_network active_event active_vertex active_count active_held active_paradox; do compile "$p"; done
done
compile active_short
for p in active_i active_ii active_iii active_iv active_network active_short active_event active_vertex active_count active_held active_paradox; do
  grep 'Output written' "$p.log"
  if grep -E 'undefined references|undefined citations|multiply defined|Rerun to get cross-references right' "$p.log"; then exit 1; fi
done
