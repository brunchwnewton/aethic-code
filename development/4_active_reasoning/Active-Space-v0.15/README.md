# Active Space · working edition 0.15

Start with Galaxy-Tests-v0.15.md for the question about observed gas. The same text appears in Part L of the full foundations. Paper I develops reference transformations and the worked example on page 7. Paper II §6.5 (pages 34–38) contains the new model, conservative energy, comparison table and figures. Figure 4 shows the older flexible disk fits. Figure 10 uses the same galaxies with observed baryon templates.

## Scope

The two papers combine the supplied versions of Paper I and its R1423 companion with recovered v0.13 material. The supplied TeX referred to missing plots. This edition uses recovered plots and new figures from the equations and tables. The original numbered results and their historical calculation references belong to the earlier authors and rounds. Their descriptions of past checks do not certify reproduction here. The old editorial comments have been omitted from these joined sources.

In particular the original r520 disk inversion, halo benchmarks and control code were unavailable. The 46.21 km/s finding is retained as reported. No claim is made to have rerun that code. The v0.13 saved forecasts and the new collective prescriptions have separate implementations and outputs. The shared-centre prescription changes the dynamics. Its observed advantage in one scaled comparison is uncertain. Forecast data have been used to explore alternatives, so the comparisons are exploratory.

## Rebuild

In papers/ keep the two original TeX filenames together and run bash build.sh with pdfLaTeX, BibTeX, Latin Modern, xr-hyper, booktabs and microtype. The documents cross-reference one another. Embedded bibliographies and rendered graphics are included. The two separately offered TeX downloads are identical copies with descriptive names.

## Calculations

From research/ use the package versions in requirements.txt. The original study is described in research/README.md. Run in a working copy because scripts regenerate files.

    python verify_saved.py
    python trials.py
    python validate_trials.py
    python check_core.py
    python core_plot.py
    python merge_figures.py

trials_predictions.csv holds one row per model and outer radius. trials.csv reports per-galaxy errors. The +s suffix denotes a common multiplicative speed adjustment learned separately for that model and galaxy from the inner curve. The baseline empirical prescription is empirical. The fixed collective weight-zero and weight-one trials are core0 and central. The disk scale and effective-radius versions are smoothhd and smoothRe. The local rules are loc0 and local. Other tags record exploratory checks, including mixtures, the gain on the observed force and the hybrid sine and tangent grids. The local-global row uses a rounded all-sample calibration and is excluded from the primary comparison. All figures are already present under papers/figures. The full rotation atlas is in research/figures.

The root SHA256SUMS lists every packaged file except the manifest itself.
