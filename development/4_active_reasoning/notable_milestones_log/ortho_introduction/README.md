# The doubled leaf · Reading and verification

**16 December 2026**

Open **Leaf-Reader.html** in a browser with native MathML support for all three chapters in one offline file. Its chapter links and equation rendering require no external service. The source references are web links. The same mathematics is in the three Markdown files using dollar-delimited TeX.

| File | Start here for |
|---|---|
| Leaf-Reductions.md | Parameter dictionary, coordinate changes, limits, axis and charge |
| Law-I.md | Quotient, symmetry proof, gravitational action and the cost of averaging |
| R494-Review.md | Detailed audit of Part III and derivations of the fluxes and angular momentum |

## Repeat the calculations

The checks use Python 3 and SymPy. The recorded run used Python 3.12.16 and SymPy 1.14.0. Run with assertions enabled, from the unzipped folder.

```sh
python -m pip install sympy==1.14.0
python checks/run_all.py
```

The runner compares fresh standard output against the included text files. Printed symbolic expressions may look different with other versions. All tests are local and use no external inputs. The last script performs multivariate polynomial reductions and can take longer than the others.

| Script in checks | What is verified |
|---|---|
| frozen.py | The four-dimensional inverse, four Maxwell divergences, ten Einstein–Maxwell–fluid equations and the trace as symbolic identities |
| reductions.py | The regular-to-circular coordinate and gauge change, determinant, Maxwell field, flux antiderivative, Komar balance and horizon polynomial |
| geometry.py | Direct Christoffel and Ricci calculation, both frozen fields and enlarged Maxwell stress and current at four rational sets of data. This imports the jet arithmetic in invariants.py. |
| structure.py | Mixed traces, transverse pairing obstruction and the equal-radius limits |
| invariants.py | Exact polynomial interpolation of the two curvature Jacobians, including rational and modular coprimality checks |
| feedback.py | Spinor weights, extremal averaging, trial fluid equation of state, and a numerical reproduction of the mean-field minima |

These are independent calculations based on the supplied notes. No external r494 source code is required. The arguments for general statements, the input assumptions and the open physical questions are in the chapters.
