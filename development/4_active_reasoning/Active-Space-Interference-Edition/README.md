# What Makes a Direction Spacious?

**Interference edition · 21 December 2026 · Ajax Benander · Author review pending**

Open `active_short.pdf` first. The new pages 1–2 explain the question, the two complementary records and the limit of neighbouring routes. The main derivation is in `active_i.pdf` on pages 10–13 and 19–20. The original attached sources were left intact. The four matching `.tex` files here are the revised working copies.

| File | Contents |
|---|---|
| `active_i.pdf` | The shared space of lifts, the conditions for interference and the scalar weight theorem. Appendix A.3 gives the conditional bridge to an action. |
| `active_ii.pdf` | Which comparisons a conditioned source could retain, the coframe phase and what additional geometry is required. |
| `active_iii.pdf` | Projected gravity and its forecast controls. The numerical trial and proposed test outside SPARC are unchanged. |
| `Active-Space-Editorial-Guide.md` | Instructions for merging and reviewing the edition, with TeX labels and source locations. |
| `changes/` | Unified comparisons against the four submitted TeX files. |
| `background/` | The two earlier development notes and the existing interactive demonstration. The papers take precedence if wording differs. |

## Build the four papers

Extract the entire folder and open a terminal in it. Use a current TeX Live installation with pdfLaTeX, BibTeX, Latin Modern, the AMS packages, geometry, xr-hyper, hyperref, microtype, graphics, fancyhdr, booktabs and xcolor. All figure files for these sources are included. Run

```sh
sh build.sh
```

The long sources write their own three bibliography databases. Keep the papers together under the included filenames for cross-references. The script makes a first pass and a BibTeX run on each long source, then three cross-reference passes. Logs are placed beside the sources. The version here uses BibTeX in place of the earlier Biber workflow. No shell escape is needed. For manual compilation the initial cross-document warnings should clear after the later passes.

## Reproduce the checks

Run these commands from the same directory with Python 3 and NumPy. Plain Python suffices for the last one.

```sh
python code/check_weights.py
python code/check_room_closure.py
python code/check_short_table.py
```

The corresponding captured outputs are in `code/`. The script `code/draw_ports.py` regenerates `ports.pdf` with Matplotlib. The room checks also cover extra examples in the background note.

The earlier `short-replay/` folder provides the selected SPARC data, fit code, grids and existing outputs used for the short table. Follow its own README to rerun that experiment in a copy of the folder. This edition checked the six pooled errors by aggregating the archived per-galaxy squared residuals. It did not refit the galaxies. The full historical audit scripts cited in the authorship records are not all part of this review package.

`SHA256SUMS.txt` lists the contents of this edition. `checks.txt` reports the local document checks and input digests.
