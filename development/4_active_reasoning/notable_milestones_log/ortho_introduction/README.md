# Projective Gravity · The doubled leaf

**Start with [Walkthrough.html](Walkthrough.html)** for the full argument. [Walkthrough.md](Walkthrough.md) is the canonical editable text. Keep dated findings in [Projective-Gravity-Observations.md](Projective-Gravity-Observations.md).

## Technical companions

Open **Reader.html** for all three writeups together. Its native MathML equations and internal links work without a network connection in a browser with MathML support. The editable originals are also included in Markdown.

1. **What-the-Full-Space-Is.md** develops the paired geometry, two real sections, zero-mass limits, five-invariant certificate and clock.
2. **Doubled-Leaf-Source.md** gives the full Einstein tensor, rank tests, currents, quotients and integrated Komar formula.
3. **Provenance-Addendum.md** is an optional draft for the author. It has not been merged or published.

## Reproduce the calculations

The code in the checks folder is independent of Claude’s program. The two input documents on the doubled leaf and its provenance were used as mathematical definitions. No hidden data files are required. The scripts use Python 3.12 and SymPy 1.14.0. From the unzipped folder, with assertions enabled, run

```sh
python -m pip install sympy==1.14.0
python checks/run_all.py
```

The runner compares six fresh console outputs against the included text transcripts. Printed expressions may vary between SymPy versions. The calculation rewrites the example CSVs inside checks/matrices with their freshly computed values.

| Script | Purpose |
|---|---|
| leaf_time.py | Both quadric pullbacks, shared rotation, clock norm and the zero-coupling comparison |
| mass.py | Exact Jacobian test with four angles and the family coupling |
| full.py | Callable metric, Ricci, Einstein, joint field and stress in the principal frame |
| validate.py | All components against independent coordinate differentiation, current, quotient metrics and CSV export |
| spectrum.py | Discriminants for full and principal-restricted tensors, with and without the given Maxwell term |
| witness.py | Exact real-root counts at two subextremal ordinary ergoregion points |
| komar.py | Finite-leaf coordinate and flux checks, angular momentum drift and its integrated reference |
| engine.py and invariants.py | Direct coordinate differentiation, connections, curvature and Taylor polynomial arithmetic |

## Matrix convention

The CSVs contain exact rational numbers. Read as text or rational expressions to avoid conversion to dates or rounded decimals. Point 0 and point 1 are the first and second examples respectively in the source note’s rank-eight table. The files have no headers. The order is (tau, x, y, phi, tau-tilde, p, v, phi-tilde).

The metric, Ricci tensor, Einstein tensor and Maxwell stress have two covariant indices in coordinate order. The current is a row of contravariant components with the normalization used in the note. The frame matrix has columns (K,L,Y,W,K-tilde,L-tilde,Y-tilde,W-tilde) in that coordinate basis. For a covariant matrix A the principal-frame result is frame.T * A * frame.

The Einstein tensor here excludes any cosmological term. The Maxwell matrix equals twice the quadratic field stress with the standard one-quarter trace term. The rank test allows an arbitrary real multiple of the metric. It counts independent signed rank-one terms without assigning them to particle species.

The comparison at seven exact points tests implementation. The formulas, their derivations, the scope of the polynomial arguments, and open physical assumptions are stated in the accompanying texts.

## Research observations

[Projective Gravity · Research observations](Projective-Gravity-Observations.md) is the canonical record for new observations. Entries 004 and 005 examine the antipodal quotient and the choice of one gravity action. Run checks/projective_base.py separately for the parity, orbital and exchange tests.
