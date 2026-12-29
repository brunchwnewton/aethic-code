# Active reasoning research kit
29 December 2026 · standalone research notes for R1505

- Start with Active-Paths.html for an adjustable two-leg comparison. Open it locally in a browser with JavaScript enabled. It makes no network requests. The control logic was checked on 60,368 combinations and the SVG was rendered separately. A full browser rendering was unavailable in the working environment.
- Active-Paths.md gives the conditional free Lagrangian theorem in §2, the curvature test in §3, and the distinct metric variations and stationarity question in §§5–8. The end of §2 links the two notes.
- Active-Flavor.md covers charge, family, mixing and color separately. See §4 for both the failed test and the exploratory equal-spectrum example. The latter used choices developed with knowledge of the benchmark.
- Both notes distinguish baseline results, mathematical implications and physical inputs. They are additions to the project. No manuscript originals were changed.

## Reproducing the calculations

Run the following from the unpacked directory in an environment with Python 3.10+, NumPy, SymPy and mpmath. The optional last command uses SciPy.

    python Active-Paths-Checks.py
    python Active-Flavor-Checks.py
    python Active-Flavor-Checks.py --scan

The included result files are the output of the paths script and the full flavor run with the optional scan. The script inputs are embedded. No downloads are needed after the dependencies are installed. Floating-point rounding and nonlinear root searches may differ slightly by platform. Passing checks validate the implemented examples and identities, not the physical existence of the proposed mechanism.

## Tested environment

Python 3.12.16 , NumPy 2.3.5 , SymPy 1.14.0 , mpmath 1.3.0 , SciPy 1.17.0
